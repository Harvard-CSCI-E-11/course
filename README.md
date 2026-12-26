# CSCI E-11 git repo
[![CI](https://github.com/Harvard-CSCI-E-11/course/actions/workflows/ci-e11.yml/badge.svg)](https://github.com/Harvard-CSCI-E-11/course/actions/workflows/ci-e11.yml)
[Coverage reports on Codecov](https://app.codecov.io/github/Harvard-CSCI-E-11/course)

This is the permanent CSCI E-11 course repository. It contains the Spring 2027 [lab instructions](doc/), sample code and templates. Use the same `~/course` checkout throughout the semester.

## Repository layout

The repository combines student-facing lab material with the staff software that
supports the course:

```text
course/
├── doc/                    Lab 0–8 writeups, images, maintenance notes
├── lab1/ … lab6/            Student assignments and starter applications
├── lab_common/             Shared web application code; labs use symlinks
├── lab7_linux/             Linux leaderboard client
├── lab7_memento/           CircuitPython client and demonstrations
├── lab8_linux/             Linux image-upload client
├── lab8_memento/           Camera programs
├── lab8/                   Student-populated server project
├── etc/
│   ├── install-e11         Workstation installer
│   └── e11-cli/
│       ├── e11/            Student CLI, staff CLI, grading infrastructure
│       ├── lambda-home/    Course website and APIs
│       ├── lambda-leaderboard/
│       ├── lambda-users-db/
│       └── tests/
├── staff/                  Staff utilities
├── tests/                  Root utility tests
├── .github/workflows/      CI workflows
└── Makefile                Cross-project checks and maintenance
```

- `lab1/` through `lab6/` contain the sequential Linux/AWS assignments and
  their starter code. Each lab that uses Python has its own `pyproject.toml`,
  lockfile, virtual environment, and `Makefile` interface.
- `lab7_linux/` and `lab8_linux/` contain Linux versions of the edge-device
  clients. `lab7_memento/` and `lab8_memento/` contain the corresponding
  CircuitPython/MEMENTO programs and host-side tools. `lab8/` is the destination
  students populate from the earlier server labs.
- `lab_common/` owns the web application files shared by labs 4--6. Those lab
  directories use relative symbolic links to the common files and to files from
  preceding labs so that the progression is visible without maintaining copied
  implementations.
- `etc/e11-cli/` is the Python package that provides the student `e11` command
  and the staff `e11admin` command. Its `lambda-home/`, `lambda-leaderboard/`,
  and `lambda-users-db/` subdirectories contain the serverless course services.
  `etc/install-e11` installs the student workstation tooling.
- `doc/` contains course-maintenance notes and lab-document sources; `staff/`
  contains staff-only utilities; and `tests/` contains tests for root-level
  utilities.
- The root `Makefile` coordinates checks across the independent subprojects.
  The repository root intentionally has no Python project or virtual
  environment of its own.

Generated directories such as `.venv/`, `node_modules/`, `.aws-sam/`, coverage
output, and local configuration files are intentionally not part of the source
layout. Run each project's documented `make` target from that project's
directory; do not assume that a virtual environment from another lab applies.

You will find the lab writeups on our [Google Drive](https://drive.google.com/drive/folders/1BexB_lGIw93CP4c6JPEMELY2m6h_qdvr).

Sign in to the course dashboard with your [HarvardKey](https://key.harvard.edu/) account.

To use this repo, log into your AWS instance and type these commands at the `$` prompt (you do not type the prompt below):
```
$ sudo apt install git
$ git clone https://github.com/Harvard-CSCI-E-11/course.git "$HOME/course"
$ "$HOME/course/etc/install-e11"
```

The installer manages shell customization in `$HOME/.bashrc.e11` and adds one
source line near the top of `$HOME/.bashrc`. Reinstalling replaces the managed
file and removes startup commands appended by older installers, so each login
shows the course status once. Keep personal shell settings in `.bashrc`.
`HOME` selects the user's startup files; `PATH` includes `$HOME/.local/bin` for
both interactive shells and remote grading commands. Run `make installer-check`
to check shell syntax and the startup migration and rerun behavior locally.

See [Student internal documentation](student_internal_documentation.md) for
how the course checkout, the installed `e11` command, and `e11 update` fit
together.

For `unsmash.py`, copy [the configuration template](csci-e-11-config-template.toml)
to `$HOME/course/csci-e-11-config.toml` and set `email` under `[general]`.
Set `COURSE_ROOT` to use another checkout. The utility saves each input with an
`-original` suffix on first use and regenerates the file from that copy on reruns.
Run `make unsmash-test` to check configuration lookup and substitution.

## Spring 2027 labs

All deadlines are at noon Eastern time.

|Lab |Due |Description | E-11 Topics  |
|----|----|---------|------------|
| [lab0](doc/Lab_0.md) |Feb 1 | [Order your microcontroller for lab7 and lab 8](https://csci-e-11.org/lab0) | Preparation |
| [lab1](lab1/) |Feb 8 | [Create an AWS EC2 instance and monitor for attacks](https://csci-e-11.org/lab1) |  Basic command line, SSH,  and Log analysis |
| [lab2](lab2/) |Feb 15 | [A web server with password-based access control](https://csci-e-11.org/lab2) |  TLS certificates and username/password access  |
| [lab3](lab3/) |Feb 22 | [A simple database-driven web app written in python](https://csci-e-11.org/lab3) |  gunicorn, flask, and SQL injection attacks|
| [lab4](lab4/) |Mar 8 | [An API server with password hashing](https://csci-e-11.org/lab4) |  password hashing|
| [lab5](lab5/) |Mar 29 | [Add images to your message board](https://csci-e-11.org/lab5) | AWS signed HTTP POSTs and URLs.|
| [lab6](lab6/) |Apr 12 | [AI image analysis with AWS Rekognition](https://csci-e-11.org/lab6) | Face detection and face matching  |
| [lab7_memento](lab7_memento/) <br> [lab7_linux](lab7_linux) | Apr 26 | [Calling APIs from a microcontroller](https://csci-e-11.org/lab7) <br> (Client code that runs on Linux) |  Introduction to IoT CircuitPython.|
| [lab8_memento](lab8_memento/) <br> [lab8_linux](lab8_linux) <br> [lab8](lab8/)| May 10| [Uploading images from the edge](https://csci-e-11.org/lab8) <br> (Client code that runs on Linux) <br> (Empty directory for lab8 server) |  AI, Internet of Things, and Cybersecurity|

This table describes each lab and the services used:

| Lab | DNS domain                      | Web Server | Application Server | API Key Prefix | AWS Technologies |
|-----|---------------------------------|------------|--------------------|----------------|-----------|
|lab1 | smashedemail.csci-e-11.org      | --         | --                 | --             | EC2|
|lab2 | smashedemail.csci-e-11.org      | nginx      | --                 | --             | EC2|
|lab3 | smashedemail-lab3.csci-e-11.org | nginx      | flask              | `lab3:`        | EC2|
|lab4 | smashedemail-lab4.csci-e-11.org | nginx      | flask              | `lab4:`        | EC2|
|lab5 | smashedemail-lab5.csci-e-11.org | nginx      | flask              | `lab5:`        | EC2, S3|
|lab6 | smashedemail-lab6.csci-e-11.org | nginx      | flask              | `lab6:`        | EC2, S3, Rekognition|
|lab7 | --                              | --         | --                 | --             | DynamoDB, Lambda _(see Note1)_ |
|lab8 | smashedemail-lab8.csci-e-11.org | nginx      | flask              | `lab8:` _(See Note2)_       | EC2, S3, Rekognition|

_Note1: on the backend, we implement lab7 with AWS DynamoDB and Lambda._

_Note2: For lab8, students set up all of the files for themselves, using lab6 as the prototype. The easy way to do this is to copy the lab6 directory into lab8 and change `lab6` to `lab8` in the various files as necessary.

_Note3:_ The lab4, lab5, lab6 and lab8 all build on a common application. The common files are in the [lab_common](lab_common/) directory, with symbolic links to the files located in lab[456] directories. You do not need to modify these files to complete the assignments. The files that are customized for each lab are present in the lab[456] directories.

The [staff/](staff/) directory is for use by the course staff. It's how we make things work! Students are welcome to look through it and ask questions of the teaching staff.

The [etc/](etc/) directory contains the source code for the `e11` command, the portions of the `e11` system that run on AWS Lambda, and the [e11 installer script](etc/install-e11).

# Python quick-start
This course assumes that you have had some introduction to the Python programming language.

We will make use of the following Python technologies. Please follow the links for documentation if you are unsur:
* [Python virtual environments](https://docs.python.org/3/library/venv.html) (e.g. venv)
* [uv](https://docs.astral.sh/uv/) to manage Python versions, virtual environments, dependencies, and packaging


# Amazon Web Services (AWS) quick-start
This course does not assume that you know how to use Amazon Web Services, but it does assume you will read all of the documentation before asking questions.

* We ask that you create a new AWS account specificly for this course.
* You will create a Linux "instance" in Amazon's [Elastic Compute Cloud (EC2)](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/concepts.html)
  * You should create an [EC2 instance type](https://aws.amazon.com/ec2/instance-types/) that qualifies for the AWS "free tier."
  * You will get a warning at the end of each month that you have nearly used up your 750 hours of free tier usage for the month.
  * As there are only 744 hours in months with 31 days, this will not result in a charge unless you have created additional instances, or if your instance is not at the free tier.
* You will be using Ubuntu Linux 26.04 LTS and Python 3.14 from the command line.
* You will edit files with either the emacs, vi or nano editors.

AWS Permissions:
* You will create an AWS Security Role called `EC2_Class_Role`  and assing it to your instance.
* The `EC2_Class_Role` will eventually have three attached permission policies:
  * `AmazonEC2ReadOnlyAccess`  (added in Lab 1)
  * `AWSAccountManagementReadOnlyAccess`  (added in Lab 1)
  * `AmazonS3FullAccess` (added in Lab 5)
