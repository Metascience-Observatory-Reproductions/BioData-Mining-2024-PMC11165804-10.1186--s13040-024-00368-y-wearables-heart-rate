# Reproducing data in "Unveiling wearables: exploring the global landscape of biometric applications and vital signs and behavioral impact" with a random number generator

**Summary**

- The article's only supplementary file is a zip of 48 text files of 30 values each: six vital signs (heart rate, breathing frequency, temperature, REM sleep, deep sleep, oxygen saturation) for each of eight behavior change techniques. 1,327 of the 1,440 values equal MATLAB's default random stream (`rng('default')`, Mersenne Twister seed 5489) as `round(a + b * rand)` with whole-number `a` and `b` (tenths for temperature).
- The 48 files are 30 consecutive draws each of that one stream, technique after technique: Induction takes draws 0-179, Self-appraisal 180-359, and so on to Provision-of-instructions at draws 1260-1439; within each technique the order is HR, BF, T, REMS, DS, OS.
- The paper presents the values as vital signs "measured" on "30 randomly selected individuals" during an 8-week experiment. It does not say they were simulated or generated.
- The paper's statistics are computed from these files: all 48 Shapiro-Wilk p-values of Table 5, all six Friedman chi-square values of Table 6 and all 48 mean ranks of Table 8 come out exactly, and 27 of the 28 technique pairs of Table 7 list the same significant vital signs.
- Of the 113 values that do not reproduce, 90 lie outside the range of their file's recipe.

## Paper

Carolina Del-Valle-Soto, Ramon A. Briseño, Leonardo J. Valdivia, Juan Arturo Nolazco-Flores. "Unveiling wearables: exploring the global landscape of biometric applications and vital signs and behavioral impact". *BioData Mining* 17, 15 (2024). DOI: [10.1186/s13040-024-00368-y](https://doi.org/10.1186/s13040-024-00368-y). Europe PMC: [PMC11165804](https://europepmc.org/article/PMC/PMC11165804).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** The article's Supplementary Material 1, `13040_2024_368_MOESM1_ESM.zip` (from the article page at [doi.org/10.1186/s13040-024-00368-y](https://doi.org/10.1186/s13040-024-00368-y), or the PMC copy at `https://pmc-oa-opendata.s3.amazonaws.com/PMC11165804.1/13040_2024_368_MOESM1_ESM.zip`), contains a folder `Data/` with 48 text files such as `HR_Self-appraisal.txt`. Each starts with a title line (`Heart rate (HR)`) and a blank line, followed by 30 numbers, one per line. `vital_signs_supplement.csv` in this repository is a transcription of all 48 files: one column per file (named as the file, without `.txt`), one row per line position 1-30. `transcribe_supplement.py` made it from the zip.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/BioData-Mining-2024-PMC11165804-10.1186--s13040-024-00368-y-wearables-heart-rate.git
   cd BioData-Mining-2024-PMC11165804-10.1186--s13040-024-00368-y-wearables-heart-rate
   ```
3. **Install.** Python 3 and:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState(5489).random_sample()`, which gives the same doubles as MATLAB's `rand` after `rng('default')`. That stream has not changed between NumPy versions. `replay.m` runs in MATLAB or GNU Octave.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   file                               stream  recipe                   reproduced
   HR_Induction                       0-29    round(63 + 32 * u)       28 of 30
   BF_Induction                      30-59    round(13 + 5 * u)        25 of 30
   T_Induction                       60-89    round(36.6 + 0.7 * u, 1) 28 of 30
   REMS_Induction                    90-119   round(20 + 5 * u)        27 of 30
   DS_Induction                     120-149   round(10 + 10 * u)       25 of 30
   OS_Induction                     150-179   round(95 + 4 * u)        26 of 30
   HR_Self-appraisal                180-209   round(63 + 30 * u)       30 of 30
   BF_Self-appraisal                210-239   round(12 + 6 * u)        27 of 30
   T_Self-appraisal                 240-269   round(36.5 + 0.8 * u, 1) 30 of 30
   REMS_Self-appraisal              270-299   round(20 + 5 * u)        30 of 30
   DS_Self-appraisal                300-329   round(10 + 10 * u)       24 of 30
   OS_Self-appraisal                330-359   round(95 + 4 * u)        30 of 30
   HR_Goal-setting                  360-389   round(63 + 29 * u)       28 of 30
   BF_Goal-setting                  390-419   round(12 + 6 * u)        27 of 30
   T_Goal-setting                   420-449   round(36.5 + 0.8 * u, 1) 26 of 30
   REMS_Goal-setting                450-479   round(20 + 5 * u)        30 of 30
   DS_Goal-setting                  480-509   round(10 + 10 * u)       23 of 30
   OS_Goal-setting                  510-539   round(95 + 4 * u)        30 of 30
   HR_Gamification                  540-569   round(72 + 26 * u)       28 of 30
   BF_Gamification                  570-599   round(14 + 4 * u)        26 of 30
   T_Gamification                   600-629   round(36.8 + 0.5 * u, 1) 28 of 30
   REMS_Gamification                630-659   round(18 + 7 * u)        27 of 30
   DS_Gamification                  660-689   round(8 + 11 * u)        25 of 30
   OS_Gamification                  690-719   round(93 + 6 * u)        28 of 30
   HR_Personalization               720-749   round(64 + 33 * u)       30 of 30
   BF_Personalization               750-779   round(13 + 6 * u)        26 of 30
   T_Personalization                780-809   round(36.6 + 0.8 * u, 1) 30 of 30
   REMS_Personalization             810-839   round(19 + 7 * u)        30 of 30
   DS_Personalization               840-869   round(10 + 8 * u)        24 of 30
   OS_Personalization               870-899   round(93 + 6 * u)        30 of 30
   HR_Behavior-self-monitoring      900-929   round(66 + 33 * u)       28 of 30
   BF_Behavior-self-monitoring      930-959   round(14 + 6 * u)        28 of 30
   T_Behavior-self-monitoring       960-989   round(36.7 + 0.8 * u, 1) 28 of 30
   REMS_Behavior-self-monitoring    990-1019  round(16 + 6 * u)        28 of 30
   DS_Behavior-self-monitoring     1020-1049  round(8 + 12 * u)        27 of 30
   OS_Behavior-self-monitoring     1050-1079  round(94 + 3 * u)        27 of 30
   HR_Social-support               1080-1109  round(70 + 30 * u)       28 of 30
   BF_Social-support               1110-1139  round(13 + 7 * u)        23 of 30
   T_Social-support                1140-1169  round(36.6 + 0.9 * u, 1) 30 of 30
   REMS_Social-support             1170-1199  round(15 + 6 * u)        30 of 30
   DS_Social-support               1200-1229  round(7 + 9 * u)         27 of 30
   OS_Social-support               1230-1259  round(92 + 4 * u)        29 of 30
   HR_Provision-of-instructions    1260-1289  round(63 + 27 * u)       30 of 30
   BF_Provision-of-instructions    1290-1319  round(12 + 6 * u)        26 of 30
   T_Provision-of-instructions     1320-1349  round(36.5 + 0.7 * u, 1) 30 of 30
   REMS_Provision-of-instructions  1350-1379  round(21 + 4 * u)        28 of 30
   DS_Provision-of-instructions    1380-1409  round(12 + 8 * u)        27 of 30
   OS_Provision-of-instructions    1410-1439  round(96 + 3 * u)        27 of 30

   113 of 1440 published values differ from the generated value (listed in not_reproduced.csv; expected 113).
   1327 of 1327 claimed values reproduced (1440 values in 48 files examined).
   ```
   Success means the last line reads `1327 of 1327 claimed values reproduced` and the exit status is 0. The script writes `compare.csv` (published, generated and diff for every reproduced cell) and `not_reproduced.csv` (the 113 other cells, with the generated value as it would be printed).
5. **Check it by hand, without this repository's code.** In a plain Python session:
   ```python
   import numpy as np
   u = np.random.RandomState(5489).random_sample(750)          # MATLAB: rng('default'); u = rand(750, 1)
   print([int(round(63 + 30 * x)) for x in u[180:184]])          # HR_Self-appraisal, values 1-4
   print([float(round(36.5 + 0.8 * x, 1)) for x in u[240:244]])  # T_Self-appraisal, values 1-4
   print([int(round(64 + 33 * x)) for x in u[720:724]])          # HR_Personalization, values 1-4
   ```
   prints
   ```
   [79, 72, 85, 69]
   [36.6, 36.7, 37.1, 36.5]
   [70, 76, 66, 81]
   ```
   These are values 1-4 of `HR_Self-appraisal.txt` (79, 72, 85, 69), of `T_Self-appraisal.txt` (36.6, 36.7, 37.1, 36.5) and of `HR_Personalization.txt` (70, 76, 66, 81).
6. **The other language.** `octave --no-gui --quiet replay.m` (or `replay` in MATLAB) ends with `1327 of 1327 claimed values reproduced in MATLAB/Octave (1440 values in 48 files examined).`

## Dataset

The supplementary zip is the article's only data file. Its 48 files are named `<vital sign>_<technique>.txt`, the same names as the rows of Table 5 ("Results of Vital Signs Shapiro-Wilk Normality Test"). What the paper says:

- Methodology: "In this way, we exposed 30 randomly selected individuals from the same sample of 180 previously mentioned for the surveys, to the 8 behavior change techniques studied (Goal setting, Induction, Provision of instructions, Social support, Self-appraisal, Behavior self-monitoring, Gamification, and, Personalization). the experiment lasted 8 weeks, one week per technique."
- Methodology: "Additionally, during the experiment, we measured the people’s vital signs to assess the impact of behavior change techniques on them."
- Methodology: "In this way, we observe the impact on vital signs such as Breathing frequency (BF), Deep sleep (DS), Heart rate (HR), Oxygen saturation (OS), REM sleep (REMS), and Temperature (T)."
- Results: "Table 6 shows the Friedman tests results where it is possible to see that there are significant differences between the sets of measures of each of the six vital signs analyzed."
- Declarations: "All participants gave their informed consent." Ethics approval: "Integrity Code of the Universidad Panamericana, validated by the Social Affairs Committee and approved by the Governing Council through resolution CR 98-22, on November 15, 2022."
- Availability of data and materials: "Data Availability can be sent to the Journal through the Supplementary Material."

The article does not mention random numbers, a seed, simulation or generated vital-sign values. Its only uses of "random" are the "30 randomly selected individuals" above.

## Finding

```matlab
% Every claimed value of the 48 supplementary files (13040_2024_368_MOESM1_ESM.zip).
% Each file is 30 consecutive draws of one MATLAB stream, in this order.
rng('default');          % MATLAB's default stream: Mersenne Twister, seed 5489
u = rand(1440, 1);       % u(k) is stream position k-1

% Induction, draws 0-179
HR_Induction   = round(63 + 32 * u(1:30));                 % heart rate, 63-95
BF_Induction   = round(13 + 5 * u(31:60));                 % breathing frequency, 13-18
T_Induction    = round(10 * (36.6 + 0.7 * u(61:90))) / 10; % temperature, 36.6-37.3
REMS_Induction = round(20 + 5 * u(91:120));                % REM sleep, 20-25
DS_Induction   = round(10 + 10 * u(121:150));              % deep sleep, 10-20
OS_Induction   = round(95 + 4 * u(151:180));               % oxygen saturation, 95-99

% Self-appraisal, draws 180-359
HR_Self_appraisal   = round(63 + 30 * u(181:210));
BF_Self_appraisal   = round(12 + 6 * u(211:240));
T_Self_appraisal    = round(10 * (36.5 + 0.8 * u(241:270))) / 10;
REMS_Self_appraisal = round(20 + 5 * u(271:300));
DS_Self_appraisal   = round(10 + 10 * u(301:330));
OS_Self_appraisal   = round(95 + 4 * u(331:360));

% Goal-setting, draws 360-539
HR_Goal_setting   = round(63 + 29 * u(361:390));
BF_Goal_setting   = round(12 + 6 * u(391:420));
T_Goal_setting    = round(10 * (36.5 + 0.8 * u(421:450))) / 10;
REMS_Goal_setting = round(20 + 5 * u(451:480));
DS_Goal_setting   = round(10 + 10 * u(481:510));
OS_Goal_setting   = round(95 + 4 * u(511:540));

% Gamification, draws 540-719
HR_Gamification   = round(72 + 26 * u(541:570));
BF_Gamification   = round(14 + 4 * u(571:600));
T_Gamification    = round(10 * (36.8 + 0.5 * u(601:630))) / 10;
REMS_Gamification = round(18 + 7 * u(631:660));
DS_Gamification   = round(8 + 11 * u(661:690));
OS_Gamification   = round(93 + 6 * u(691:720));

% Personalization, draws 720-899
HR_Personalization   = round(64 + 33 * u(721:750));
BF_Personalization   = round(13 + 6 * u(751:780));
T_Personalization    = round(10 * (36.6 + 0.8 * u(781:810))) / 10;
REMS_Personalization = round(19 + 7 * u(811:840));
DS_Personalization   = round(10 + 8 * u(841:870));
OS_Personalization   = round(93 + 6 * u(871:900));

% Behavior-self-monitoring, draws 900-1079
HR_Behavior_self_monitoring   = round(66 + 33 * u(901:930));
BF_Behavior_self_monitoring   = round(14 + 6 * u(931:960));
T_Behavior_self_monitoring    = round(10 * (36.7 + 0.8 * u(961:990))) / 10;
REMS_Behavior_self_monitoring = round(16 + 6 * u(991:1020));
DS_Behavior_self_monitoring   = round(8 + 12 * u(1021:1050));
OS_Behavior_self_monitoring   = round(94 + 3 * u(1051:1080));

% Social-support, draws 1080-1259
HR_Social_support   = round(70 + 30 * u(1081:1110));
BF_Social_support   = round(13 + 7 * u(1111:1140));
T_Social_support    = round(10 * (36.6 + 0.9 * u(1141:1170))) / 10;
REMS_Social_support = round(15 + 6 * u(1171:1200));
DS_Social_support   = round(7 + 9 * u(1201:1230));
OS_Social_support   = round(92 + 4 * u(1231:1260));

% Provision-of-instructions, draws 1260-1439
HR_Provision_of_instructions   = round(63 + 27 * u(1261:1290));
BF_Provision_of_instructions   = round(12 + 6 * u(1291:1320));
T_Provision_of_instructions    = round(10 * (36.5 + 0.7 * u(1321:1350))) / 10;
REMS_Provision_of_instructions = round(21 + 4 * u(1351:1380));
DS_Provision_of_instructions   = round(12 + 8 * u(1381:1410));
OS_Provision_of_instructions   = round(96 + 3 * u(1411:1440));
```

- **Distributions.** Every file is one uniform draw per value, scaled to a range and rounded to an integer (temperature to 0.1 °C). The ranges differ between techniques: heart rate 63-95 under Induction, 72-98 under Gamification, 70-100 under Social-support; REM sleep 20-25 under Goal-setting, 15-21 under Social-support.
- **Stream positions.** File *k* (0-based, in the order above) is draws 30*k* to 30*k* + 29. No draw is skipped or reused. Each file's own position reproduces 23-30 of its 30 values; no other position in the first 20,000 draws reproduces more than 17 (check 1).
- **Constants.** For each file, the `a` and `b` above reproduce 23-30 values; the best other pair on the same grid reproduces at most 22 (check 2). 11 of the 48 ranges equal Table 4's "Typical values" exactly, for example temperature 36.5-37.3 °C and REM sleep 20-25% (check 5).
- **Derived values.** None: every claimed cell is one draw.
- The paper does not say these values were simulated or generated.

See "How to reproduce" for running and checking it.

## Published vs generated values

Generated values are rounded as printed; `*` marks a cell that does not reproduce. Rows 1, 2 and 30 of every file, in stream order. All cells: `compare.csv` (1,327 reproduced) and `not_reproduced.csv` (113). Table built by `readme_tables.py`.

<table>
<tr><th rowspan="2">file (.txt)</th><th rowspan="2">stream positions</th><th colspan="2">row 1</th><th colspan="2">row 2</th><th colspan="2">row 30</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>HR_Induction</td><td>0-29</td><td>89</td><td>89</td><td>92</td><td>92</td><td>68</td><td>68</td></tr>
<tr><td>BF_Induction</td><td>30-59</td><td>17</td><td>17</td><td>11*</td><td>13</td><td>14</td><td>14</td></tr>
<tr><td>T_Induction</td><td>60-89</td><td>37.1</td><td>37.1</td><td>36.8</td><td>36.8</td><td>37.0</td><td>37.0</td></tr>
<tr><td>REMS_Induction</td><td>90-119</td><td>20</td><td>20</td><td>20</td><td>20</td><td>22</td><td>22</td></tr>
<tr><td>DS_Induction</td><td>120-149</td><td>11</td><td>11</td><td>20</td><td>20</td><td>12</td><td>12</td></tr>
<tr><td>OS_Induction</td><td>150-179</td><td>97</td><td>97</td><td>95</td><td>95</td><td>97</td><td>97</td></tr>
<tr><td>HR_Self-appraisal</td><td>180-209</td><td>79</td><td>79</td><td>72</td><td>72</td><td>81</td><td>81</td></tr>
<tr><td>BF_Self-appraisal</td><td>210-239</td><td>13</td><td>13</td><td>14</td><td>14</td><td>15</td><td>15</td></tr>
<tr><td>T_Self-appraisal</td><td>240-269</td><td>36.6</td><td>36.6</td><td>36.7</td><td>36.7</td><td>37.1</td><td>37.1</td></tr>
<tr><td>REMS_Self-appraisal</td><td>270-299</td><td>21</td><td>21</td><td>23</td><td>23</td><td>22</td><td>22</td></tr>
<tr><td>DS_Self-appraisal</td><td>300-329</td><td>11</td><td>11</td><td>17</td><td>17</td><td>10*</td><td>16</td></tr>
<tr><td>OS_Self-appraisal</td><td>330-359</td><td>96</td><td>96</td><td>97</td><td>97</td><td>96</td><td>96</td></tr>
<tr><td>HR_Goal-setting</td><td>360-389</td><td>64</td><td>64</td><td>79</td><td>79</td><td>66</td><td>66</td></tr>
<tr><td>BF_Goal-setting</td><td>390-419</td><td>17</td><td>17</td><td>14*</td><td>17</td><td>16</td><td>16</td></tr>
<tr><td>T_Goal-setting</td><td>420-449</td><td>37.1</td><td>37.1</td><td>36.8</td><td>36.8</td><td>36.8</td><td>36.8</td></tr>
<tr><td>REMS_Goal-setting</td><td>450-479</td><td>25</td><td>25</td><td>20</td><td>20</td><td>23</td><td>23</td></tr>
<tr><td>DS_Goal-setting</td><td>480-509</td><td>16</td><td>16</td><td>17</td><td>17</td><td>10*</td><td>16</td></tr>
<tr><td>OS_Goal-setting</td><td>510-539</td><td>97</td><td>97</td><td>98</td><td>98</td><td>97</td><td>97</td></tr>
<tr><td>HR_Gamification</td><td>540-569</td><td>81</td><td>81</td><td>76</td><td>76</td><td>78</td><td>78</td></tr>
<tr><td>BF_Gamification</td><td>570-599</td><td>17</td><td>17</td><td>18</td><td>18</td><td>14</td><td>14</td></tr>
<tr><td>T_Gamification</td><td>600-629</td><td>37.2</td><td>37.2</td><td>37.1</td><td>37.1</td><td>37.3</td><td>37.3</td></tr>
<tr><td>REMS_Gamification</td><td>630-659</td><td>23</td><td>23</td><td>22</td><td>22</td><td>21</td><td>21</td></tr>
<tr><td>DS_Gamification</td><td>660-689</td><td>9</td><td>9</td><td>13</td><td>13</td><td>12</td><td>12</td></tr>
<tr><td>OS_Gamification</td><td>690-719</td><td>94</td><td>94</td><td>93</td><td>93</td><td>94</td><td>94</td></tr>
<tr><td>HR_Personalization</td><td>720-749</td><td>70</td><td>70</td><td>76</td><td>76</td><td>74</td><td>74</td></tr>
<tr><td>BF_Personalization</td><td>750-779</td><td>16</td><td>16</td><td>14</td><td>14</td><td>20*</td><td>15</td></tr>
<tr><td>T_Personalization</td><td>780-809</td><td>37.2</td><td>37.2</td><td>37.0</td><td>37.0</td><td>37.1</td><td>37.1</td></tr>
<tr><td>REMS_Personalization</td><td>810-839</td><td>24</td><td>24</td><td>21</td><td>21</td><td>20</td><td>20</td></tr>
<tr><td>DS_Personalization</td><td>840-869</td><td>11</td><td>11</td><td>16</td><td>16</td><td>11</td><td>11</td></tr>
<tr><td>OS_Personalization</td><td>870-899</td><td>94</td><td>94</td><td>93</td><td>93</td><td>97</td><td>97</td></tr>
<tr><td>HR_Behavior-self-monitoring</td><td>900-929</td><td>99</td><td>99</td><td>72</td><td>72</td><td>80</td><td>80</td></tr>
<tr><td>BF_Behavior-self-monitoring</td><td>930-959</td><td>15</td><td>15</td><td>14</td><td>14</td><td>14</td><td>14</td></tr>
<tr><td>T_Behavior-self-monitoring</td><td>960-989</td><td>37.3</td><td>37.3</td><td>37.3</td><td>37.3</td><td>37.4</td><td>37.4</td></tr>
<tr><td>REMS_Behavior-self-monitoring</td><td>990-1019</td><td>18</td><td>18</td><td>21</td><td>21</td><td>22</td><td>22</td></tr>
<tr><td>DS_Behavior-self-monitoring</td><td>1020-1049</td><td>11</td><td>11</td><td>12</td><td>12</td><td>18</td><td>18</td></tr>
<tr><td>OS_Behavior-self-monitoring</td><td>1050-1079</td><td>97</td><td>97</td><td>94</td><td>94</td><td>96</td><td>96</td></tr>
<tr><td>HR_Social-support</td><td>1080-1109</td><td>82</td><td>82</td><td>88</td><td>88</td><td>92</td><td>92</td></tr>
<tr><td>BF_Social-support</td><td>1110-1139</td><td>15</td><td>15</td><td>15</td><td>15</td><td>22*</td><td>13</td></tr>
<tr><td>T_Social-support</td><td>1140-1169</td><td>37.1</td><td>37.1</td><td>37.0</td><td>37.0</td><td>37.0</td><td>37.0</td></tr>
<tr><td>REMS_Social-support</td><td>1170-1199</td><td>18</td><td>18</td><td>19</td><td>19</td><td>20</td><td>20</td></tr>
<tr><td>DS_Social-support</td><td>1200-1229</td><td>12</td><td>12</td><td>11</td><td>11</td><td>8</td><td>8</td></tr>
<tr><td>OS_Social-support</td><td>1230-1259</td><td>96</td><td>96</td><td>94</td><td>94</td><td>95</td><td>95</td></tr>
<tr><td>HR_Provision-of-instructions</td><td>1260-1289</td><td>77</td><td>77</td><td>80</td><td>80</td><td>88</td><td>88</td></tr>
<tr><td>BF_Provision-of-instructions</td><td>1290-1319</td><td>17</td><td>17</td><td>21*</td><td>17</td><td>17</td><td>17</td></tr>
<tr><td>T_Provision-of-instructions</td><td>1320-1349</td><td>36.8</td><td>36.8</td><td>36.6</td><td>36.6</td><td>36.8</td><td>36.8</td></tr>
<tr><td>REMS_Provision-of-instructions</td><td>1350-1379</td><td>21</td><td>21</td><td>24</td><td>24</td><td>23</td><td>23</td></tr>
<tr><td>DS_Provision-of-instructions</td><td>1380-1409</td><td>20</td><td>20</td><td>16</td><td>16</td><td>9*</td><td>18</td></tr>
<tr><td>OS_Provision-of-instructions</td><td>1410-1439</td><td>98</td><td>98</td><td>97</td><td>97</td><td>96</td><td>96</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Stream layout.** The 48 files sit at draws 0, 30, 60 … 1410 of one stream, in the order of the Finding code. With each file's recipe, its own position reproduces 23-30 values and the best other position among the first 20,000 draws at most 17.
2. **Constants.** In every file the chosen `a`, `b` reproduce at least 7 more values than any other pair on the same grid (best other: 14-22).
3. **Rounding.** No generated value is within 1e-4 of a rounding boundary, so MATLAB's and NumPy's `round` give the same 1,440 values.
4. **Cells that do not reproduce (113).** 90 lie outside their recipe's range, for example 100 twice in `HR_Gamification` (range 72-98), and 61 and 96 in `HR_Goal-setting` (range 63-92). 35 are higher than the generated value and 78 lower. Breathing frequency (32) and deep sleep (38) have the most; Self-appraisal (9) and Personalization (10) the fewest. 14 files have none.
5. **Table 4** ("Vital signs metrics", "Typical values"). 30 of the 48 recipe ranges lie inside the typical range of their vital sign, and 11 equal it. 210 published cells lie outside the typical ranges; 83 of them are cells that do not reproduce.
6. **Table 5** (Shapiro-Wilk). All 48 "Sig." values equal the p-values computed from the published files, to 3 decimals.
7. **Table 6** (Friedman, N = 30, 7 D.F.). All six chi-square values equal those computed from the files, pairing the eight files of a vital sign by line number: BF 26.883, DS 43.474, HR 34.538, OS 70.931, REMS 99.556, T 41.109.
8. **Table 8** (Friedman mean ranks). All 48 equal the files' mean ranks.
9. **Table 7** (post-hoc Wilcoxon). With the normal approximation, no continuity correction and p < 0.05, 27 of the 28 technique pairs list exactly the vital signs significant in the files, and every underlined sign is one where the row's technique has the larger signed-rank sum (88 of 88). For Personalization against Provision-of-instructions the files also give temperature, which the table does not list.
10. **The generated values alone.** With the 113 cells that do not reproduce set back to their generated value, all six Friedman tests stay significant (chi-square HR 34.319, BF 26.142, T 39.942, REMS 107.501, DS 46.889, OS 84.384). 30 of 48 generated files have Shapiro-Wilk p < 0.05, against 28 of the published files.
11. **Size.** Every file holds 30 values, the "30 randomly selected individuals" of the Methodology.

## Figures

The article's five figures show wearable uses, advantages, disadvantages and satisfaction (Figs. 4 and 5: "Percentage of satisfaction with behavioral change techniques with the use of wearables" and "Level of average satisfaction by behavioral change techniques activities"). None plots the vital-sign files, so there is no figure comparison.

## Not explained

- **113 cells** (`not_reproduced.csv`) differ from the generated value, with the patterns in check 4: 90 lie outside the recipe's range. No other recipe was found for them. They change the Friedman chi-square values by between 0.2 (HR) and 13.5 (OS) (check 10).
- **Table 7, one cell.** Personalization against Provision-of-instructions: the files give a Wilcoxon p < 0.05 for temperature too (check 9).

## Open checks

- An earlier version of this work (preprint, thesis or conference paper) was not searched for.
- The survey results (Tables 1-3, 9; Figs. 1-5) have no supplementary data and were not checked.
- Which software the authors used for the statistics is not stated; the Wilcoxon settings in check 9 were chosen because they reproduce the table.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-21). The screen read 5 of the 48 files (`HR_Gamification`, `HR_Goal-setting`, `HR_Personalization`, `HR_Provision-of-instructions`, `HR_Self-appraisal`) and matched all five; the other 43 files were found from them.
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Related reproductions

- [Int-J-Environ-Res-Public-Health-2023-PMC10094687-10.3390--ijerph20075268-vital-signs](https://github.com/Metascience-Observatory-Reproductions/Int-J-Environ-Res-Public-Health-2023-PMC10094687-10.3390--ijerph20075268-vital-signs): Del-Valle-Soto C., Valdivia L.J., López-Pimentel J.C., Visconti P. "Comparison of Collaborative and Cooperative Schemes in Sensor Networks for Non-Invasive Monitoring of People at Home", *Int. J. Environ. Res. Public Health* 20(7), 5268 (2023). Shared authors: Carolina Del-Valle-Soto, Leonardo J. Valdivia (both at Universidad Panamericana in both papers). Its supplementary zip holds 18 vital-sign text files in the same format (title line, blank line, values), built as `round(a + b * rand)` from MATLAB's default stream starting at draw 0, so its files and these use the same draws with different constants.
- [Sensors-2025-PMC11946738-10.3390--s25061931-jamming-energy-recovery-times](https://github.com/Metascience-Observatory-Reproductions/Sensors-2025-PMC11946738-10.3390--s25061931-jamming-energy-recovery-times): Del-Valle-Soto C., Valdivia L.J., Velázquez R., Del-Puerto-Flores J.A., Varela-Aldás J., Visconti P. "Adaptive Jamming Mitigation for Clustered Energy-Efficient LoRa-BLE Hybrid Wireless Sensor Networks", *Sensors* 25(6), 1931 (2025). Shared authors: Carolina Del-Valle-Soto, Leonardo J. Valdivia. Its supplementary text files are `a + b * rand` from MATLAB's default stream, also from draw 0, one file after another, with a small set of cells that do not reproduce.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | , column 'Heart' | `np.random.seed(5489)`, then `72 + 26 * np.random.random_sample(570)` | `rng('default')`, then `72 + 26 * rand(570, 1)` | 540–569 | 28 of 28 |
| F2B1 | , column 'Heart' | `np.random.seed(5489)`, then `63 + 29 * np.random.random_sample(390)` | `rng('default')`, then `63 + 29 * rand(390, 1)` | 360–389 | 28 of 28 |
| F3B1 | , column 'Heart' | `np.random.seed(5489)`, then `64 + 33 * np.random.random_sample(750)` | `rng('default')`, then `64 + 33 * rand(750, 1)` | 720–749 | 30 of 30 |
| F4B1 | , column 'Heart' | `np.random.seed(5489)`, then `63 + 27 * np.random.random_sample(1290)` | `rng('default')`, then `63 + 27 * rand(1290, 1)` | 1260–1289 | 30 of 30 |
| F5B1 | , column 'Heart' | `np.random.seed(5489)`, then `63 + 30 * np.random.random_sample(210)` | `rng('default')`, then `63 + 30 * rand(210, 1)` | 180–209 | 30 of 30 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | the paper, the values, the generating recipe, checks, what is not explained, status |
| `vital_signs_supplement.csv` | the 48 supplementary files, transcribed (column = file name, row = line position 1-30) |
| `transcribe_supplement.py` | makes `vital_signs_supplement.csv` from the downloaded zip |
| `replay.py` | regenerates the values with NumPy and compares every cell; exits non-zero on any mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | the same recipe in MATLAB/GNU Octave (Octave loads the seed-5489 state) |
| `checks.py` | consistency checks: stream layout, constants, cells that do not reproduce, Tables 4-8 recomputed |
| `readme_tables.py` | prints the "Published vs generated values" table |
| `compare.csv` | published value, generated value (the generator's exact output) and diff (published − generated) for the 1,327 reproduced cells, written by `replay.py` |
| `not_reproduced.csv` | the 113 cells that do not reproduce, with the generated value as printed, written by `replay.py` |
| `requirements.txt` | NumPy, and SciPy for `checks.py` |
| `sources/` | downloaded article and zip for local reference; not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "This research received no external funding."
