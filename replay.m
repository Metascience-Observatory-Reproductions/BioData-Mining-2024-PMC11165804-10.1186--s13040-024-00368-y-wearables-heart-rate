% Replay the 48 supplementary files of Del-Valle-Soto et al., BioData Mining 17, 15 (2024), from
% MATLAB's default random stream. Runs in MATLAB and in GNU Octave:
%   octave --no-gui --quiet replay.m
% In Octave the MATLAB default state (Mersenne Twister, seed 5489) is loaded from
% mt19937_seed5489_state.txt; in MATLAB rng('default') gives the same stream.

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end
u = rand(1440, 1);   % u(1) is stream position 0

% Columns of vital_signs_supplement.csv after the row number, in stream order: for each technique
% (Induction, Self-appraisal, Goal-setting, Gamification, Personalization,
% Behavior-self-monitoring, Social-support, Provision-of-instructions) the vital signs
% HR, BF, T, REMS, DS, OS. File j is round(a + b * u) over stream positions 30*(j-1) .. 30*(j-1) + 29.
% One row per technique: a and b for HR, BF, T, REMS, DS, OS.
a = [63 13 36.6 20 10 95; 63 12 36.5 20 10 95; 63 12 36.5 20 10 95; 72 14 36.8 18 8 93; ...
     64 13 36.6 19 10 93; 66 14 36.7 16 8 94; 70 13 36.6 15 7 92; 63 12 36.5 21 12 96];
b = [32 5 0.7 5 10 4; 30 6 0.8 5 10 4; 29 6 0.8 5 10 4; 26 4 0.5 7 11 6; ...
     33 6 0.8 7 8 6; 33 6 0.8 6 12 3; 30 7 0.9 6 9 4; 27 6 0.7 4 8 3];
expected_not_reproduced = [2 5 2 3 5 4  0 3 0 0 6 0  2 3 4 0 7 0  2 4 2 3 5 2 ...
                           0 4 0 0 6 0  2 2 2 2 3 3  2 7 0 0 3 1  0 4 0 2 3 3];

d = csvread('vital_signs_supplement.csv', 1, 0);
pub = d(:, 2:end);
ok = 0; claimed = 0; failed = false;
for t = 1:8
  for v = 1:6
    j = 6*(t-1) + v;
    g = a(t, v) + b(t, v) * u(30*(j-1) + (1:30));
    if v == 3
      printed = round(10 * g) / 10;   % temperature, 1 decimal
    else
      printed = round(g);
    end
    k = abs(pub(:, j) - printed) < 1e-9;
    if 30 - nnz(k) ~= expected_not_reproduced(j)
      failed = true;
    end
    ok = ok + nnz(k);
    claimed = claimed + 30 - expected_not_reproduced(j);
  end
end
fprintf('%d of %d claimed values reproduced in MATLAB/Octave (1440 values in 48 files examined).\n', ok, claimed);
if failed || ok ~= claimed
  exit(1);
end
