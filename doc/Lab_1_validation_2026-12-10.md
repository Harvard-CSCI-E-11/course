# Lab 1 walkthrough and screenshot review — December 10, 2026

## VM walkthrough

Created exactly one new VM through the authenticated Chrome **Stack of Dreams** console. The original instance was already terminated before this work began.

| Item | Verified result |
| --- | --- |
| Name / instance ID | `e11-lab1-validation` / `i-0fe3e0750a84b316b` |
| Region | Ohio, `us-east-2` |
| Image / size | Ubuntu 26.04.1 LTS, x86_64; `t3.micro`; 8 GiB gp3 |
| Public IP | `3.137.219.227` |
| Course DNS | `sgarfinkelfas.csci-e-11.org` and `sgarfinkelfas-lab1.csci-e-11.org` both resolve to this IP |
| Login | EC2 Instance Connect in the browser, username `ubuntu` |
| Key pair | ED25519, `e11-lab1-validation-20261210`; browser completed the `.pem` download |
| Network | Security group `sg-04ecc3742536b32da`, public TCP 22, 80, 443, confirmed from the EC2 API |
| AWS access | Default service access left off; `EC2_Class_Role` created with the two documented read-only policies and attached successfully |
| Installer | Cloned `course.git` at `00a794ade7d0242d2454590fccd8908366d5f0b0`; installer completed |
| Journald | Edited with nano; `Storage=persistent`, `MaxRetentionSec=6month`; daemon active and journal files present on disk |
| Practice intruder | Removed the installer-created account with `deluser` |
| Course registration | Completed after the user signed into HarvardKey; no previous instance registration existed |
| Grader access | Dashboard reported **Access On** for the new public IP |
| Local and remote grading | Both **5.0/5.0**, passing all three current checks; remote result visible on the dashboard at 08:56 EST |
| Final AWS health | Running; system and instance checks both `ok`; only one nonterminated instance listed in this region |

The instance remains running for observation. No “Invalid user” SSH entries were present when checked at approximately 09:00 EST. Waiting longer may produce attacks; an empty result is not a configuration failure.

## Grading confirmation change

Updated `etc/e11-cli/e11/main.py` and installed the same candidate on this VM using the existing Makefile install target. Its source hash matches the locally reviewed candidate: `811184600c0518babaae4fe1a87ea9d3c0097e5bbb5a0d79dffd85047bd177a5`.

- A perfect local score now asks `Request grading now? [Y]/n:`.
- Enter, `y`, and `Y` accept; `n` and `N` decline. Invalid answers are retried; EOF or Ctrl-C cancels.
- Missing or blank course keys produce an error before the prompt or remote grading request. The ordinary `grade` path also checks for missing credentials.
- Direct VM verification: no-key configuration produced the error; `N` returned to the shell; Enter submitted a real remote request that scored 5.0/5.0.
- Local lint and type checks passed. Required completion review round 1 found no actionable defects. No new test file or test target remains, per the user's instruction.

The source and documentation changes are local and uncommitted. The test VM has the updated CLI; other installations will need the change published before `e11 update` can obtain it.

![Confirmed local prompt followed by a successful remote grade](images/lab1-review-20261210/1-remote-grade.png)

## Screenshots that need changing

Only one existing image needs replacement, and one missing intermediate screen needs adding. Both changes are already in `Lab_1.md`; the original image files were preserved.

| Existing image / location | Problem | Action taken |
| --- | --- | --- |
| `images/1-launchform.png` (`image10`) | Shows Amazon Linux, `t2.micro`, the old key-pair heading, and obsolete 750-hour free-tier text. Students could copy the wrong image/type or assume a zero bill. | Replaced its use with the current launch/network snapshot below. A separate Ubuntu/type snapshot is also available. |
| After `images/1-rolewarning.png`, before the IAM wizard | **Create new IAM role** now opens an embedded panel with Systems Manager and CloudWatch policies selected. The old sequence skips this screen and may lead students to attach unintended policies. | Added the current panel snapshot and the instruction to click **create role in IAM** to reach the full wizard. |

![Current launch and network settings](images/lab1-review-20261210/1-launch-net.png)

![New intermediate role creation panel](images/lab1-review-20261210/1-role-panel.png)

## Images that can stay

- `1-connect-page.png`: already shows the current **In web browser → Public subnet access / EC2 Instance Connect** layout. Fixed the prose that incorrectly called it a tab named “EC2 Instance Connect”; no replacement needed.
- Existing launch-success, instance-details, Connect-button, and terminal images remain useful when labeled as examples with different IDs and addresses.
- Existing IAM action, trusted-entity, policy-selection, refresh, and role-selection images still identify the relevant controls. Added the missing panel step, corrected policy-name capitalization, and explained old instance types in those examples.
- Account and MFA images explicitly distinguish new and legacy consoles. Their flows were not recreated in this walkthrough, so this review does not certify those screens as current.

The two inserted images were inspected directly in the open Typora document and render correctly.

## PNG cleanup and Markdown compatibility

At the user's request, the existing launch and IAM panel PNGs were edited without taking new screenshots: visible pointers and their halos were removed, and the panel's role-name field now reads `EC2_Class_Role`.

GitHub removes inline image styles such as Typora's `zoom:50%`; its Markdown API confirmed that behavior. The six affected PNGs were physically reduced to half their original width and height, and the sizing attributes were removed in favor of ordinary Markdown image syntax. At the user's further request, `1-aws-access.png` and `1-create.png` (the `image2` reference) were also reduced to half size, rounded to the nearest pixel. The other screenshots retain their sizes. See [GitHub's rendering and sanitization explanation](https://github.com/github/markup#github-markup).

All 13 timestamp-named Typora images referenced by Lab 1 now have descriptive filenames under 20 characters, including `.png`. The additional walkthrough captures also use short names. Markdown paths and alt text were updated.

## Instruction errors corrected

Updated launch/navigation labels, one-instance and public-IP checks, automatic private-key download wording, the IAM panel transition, and the repository link. Added the missing spending-alert section and the `wtmpdb` prerequisite for `last`. Corrected package-update claims, journal persistence and maximum-retention semantics, message versus SSH-service filtering, empty-journal output, the Ubuntu SSH key path, and the retired port-80 task in `lab1/README.md`.

The STS explanation now distinguishes credentials from policy permissions: [AWS documents that GetCallerIdentity needs no explicit allow policy](https://docs.aws.amazon.com/STS/latest/APIReference/API_GetCallerIdentity.html). The cost and retention wording follows [AWS Free Tier information](https://aws.amazon.com/free/), [budget-template instructions](https://docs.aws.amazon.com/cost-management/latest/userguide/budget-templates.html), [EC2 stop/start behavior](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Stop_Start.html), and the [journald manual](https://www.freedesktop.org/software/systemd/man/latest/journald.conf.html).

## Limits of this walkthrough

Account signup, MFA enrollment, and budget/spend-limit configuration were not performed; the task began in an authenticated, existing project. Six-month retention was checked by configuration, not by waiting six months. Canvas synchronization was not tested.

The course email list shows the registration and grade messages as **accepted** by SES; inbox delivery remains unverified. Automatic approval review blocked opening the private message content because that additional sensitive account content lacked specific authorization. No message content was opened after that rejection.

Captures are in [`images/lab1-review-20261210/`](images/lab1-review-20261210/): launch image/type, network settings, connection form, IAM panel, original local check, new grading prompt, and successful remote grading. No private key contents or current course key were saved in these captures.
