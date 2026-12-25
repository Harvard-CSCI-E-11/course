# **![][image1]**

```
CSCI E-11: Artificial Intelligence, the Internet-of-Things, and Cybersecurity
Harvard Extension School
Spring 2027
```


# Lab 1 - Instance – Create an AWS EC2 instance and monitor for attacks

## Introduction

Welcome to the first lab! We will be using Amazon Web Services (AWS) for our labs.

AWS allows you to create virtual machines, store information, and run AI services within the company's "cloud." By "cloud," we mean Amazon's data centers, which are arranged into availability zones within geographic regions worldwide. See [Regions and Availability Zones](https://aws.amazon.com/about-aws/global-infrastructure/regions_az/) for further information.

**For this class, we request that you create a separate AWS account.** Eligible new AWS customers can receive up to $200 in [AWS Free Tier](https://aws.amazon.com/free/) credits: $100 at signup and up to $100 more for completing qualifying activities. The Free plan lasts up to 6 months or until its credits run out. Check your account's credit expiration dates, especially if you upgrade to a Paid plan.

**For this course, use the AWS Paid plan so that you can access the required services and features. The Free plan supports some AI services, but not every service or feature. Eligible credits can still apply on the Paid plan; usage beyond your credits can be billed. Follow AWS's current payment-verification instructions during signup.**

**Note also —  Traditionally AWS budgets were only advisory, but new AWS accounts can be configured with a *Spend Limit*. Limits are being rolled out now, and may or may not be available on your new account. They are not available on legacy accounts.**

Each Lab will involve making configuration changes and installing software on either a virtual computer in the AWS cloud or on the Raspberry Pi that you purchased in Lab 0. We provide you software to get you going on the virtual machines in the cloud and to run on your Raspberry Pi. All you have to do is type the commands that we provide, and you should be able to get a B on each Lab! Getting an A for each lab will require that you do some additional creative work.

Grading for the labs is automatic. You will run the `grade` command (`e11 grade lab1` for lab1) which will cause our grader to log into your computer and check it out. You will then get a report of what works and what didn't work. You can rerun the grading command as many times as you want.

You can use `e11 check lab1` to run the tests locally. After a perfect score, the command asks **`Request grading now? [Y]/n:`**. Press Enter or type `y`/`Y` to request remote grading, or type `n`/`N` to keep the check local. A missing or blank course key produces an error instead of a grading prompt or request. The local check runs faster than remote grading.

## Lab objectives

Here are the objectives for Lab 1

* Understand the account structure of AWS.
* Create your AWS account.
* Set up budgets for AWS account, so that you will be alerted if your spending goes too high.
* Create a virtual machine with a “ssh” server running to allow remote login.
* Log into the course dashboard and obtain a **course key**.
* Download and install the `e11` tools.
* Register your virtual machine using the e11 tool.
* Obtain your own DNS name that you will use for upcoming labs.
* Configure persistent logs with a maximum retention time of 6 months.
* Wait to see who or what attacks your machine.

**Grading:** When you are ready, use the `grade` command to request that your virtual machine be graded. When you do this, our dashboard will log into your virtual machine, run some tests, and report to you which of the tests you have passed. To get an A on the lab assignment in Canvas, your VM needs to pass all of the tests. If you don’t pass them the first time, don’t worry — you can ask it to be regraded as many times as necessary. The highest grade is the one that is transferred from the dashboard to Canvas.

**Ed Discussion Board for lab1:** You are invited to post questions or what you have learned about the virtual machine on the Ed discussion board for **Lab1**. This discussion is optional and will not be graded.

# **Getting started — first read the docs!**

If you have never used AWS before, expect to feel a little overwhelmed. Amazon is the world’s largest cloud infrastructure provider, and AWS has hundreds of different offerings. Fortunately, you only need to use a small number of them to be successful in this lab and in the course.

We recommend looking at these pages:

* [An Introduction to AWS](https://www.youtube.com/watch?v=gv4m1fjuthU) — Amazon’s intro video
* [https://aws.amazon.com/about-aws/](https://aws.amazon.com/about-aws/)
* [https://aws.amazon.com/what-is-aws/](https://aws.amazon.com/what-is-aws/)
* [https://aws.amazon.com/what-is-cloud-computing/](https://aws.amazon.com/what-is-cloud-computing/)
* [https://aws.amazon.com/about-aws/global-infrastructure/regions_az/](https://aws.amazon.com/about-aws/global-infrastructure/regions_az/)

For our first lab, we will only be using the following AWS offerings:

* Amazon’s Billing and Account Management system to create your account.
* AWS Elastic Compute Cloud (EC2), to create a virtual machine

AWS services are located in [AWS regions](https://aws.amazon.com/about-aws/global-infrastructure/regions_az/) throughout the world. You can use whichever region you wish.

If you live near the East Coast of the US, you will likely want to use **us-east-1** or **us-east-2**. Although **us-east-1** is the more popular, you should check out **us-east-2** because it frequently has lower prices and is sometimes more reliable than **us-east-1**, which was the first AWS region and is still one of the most heavily used.

If you have questions about AWS, we strongly recommend consulting the AWS documentation before searching Google. The AWS documentation is well written and frequently goes into greater detail than the answers you will find on Medium or Stack Overflow. Although these services all have their place, we have literally wasted hours trying to get working code, only to find what we needed in the documentation with just a few minutes of searching.

You can find the AWS documentation here:

* [https://docs.aws.amazon.com/](https://docs.aws.amazon.com/)

Another excellent way to learn about AWS is to use ChatGPT, Claude, Gemini. Amazon also has its own chatbot, but — oddly — it is quite slow, and it is not as good at answering questions about configuring AWS services than the other AI engines. However, it can debug your AWS account. So give them all a try.

## **Amazon's AWS User Interface**

We have tried to include step-by-step instructions and screenshots, where appropriate, of Amazon's user interface. Amazon makes frequent changes, however, and in the fall of 2026 Amazon dramatically changed the sign-up procedure, sending many new users to the **AWS Builder** experience.

We've tried our best below to give you useful instructions, but Amazon's online information should always be your first source of information.  If you are confused, please post your questions and even your screenshots in the [Ed discussion board](https://edstem.org/us/courses/108391/discussion).

## **Accessibility**

Accessibility is an important part of modern computing. “Accessibility” broadly means making sure that computing systems can be used by people who may have issues perceiving information on a computer’s display (such as people who are color blind) or operating a computer through the traditional keyboard and mouse interface (such as people with limited dexterity).

If you are interested in accessibility issues, you can learn more about how AWS addresses those issues here:

* [https://aws.amazon.com/accessibility/](https://aws.amazon.com/accessibility/)
* [https://cloudscape.design/foundation/core-principles/accessibility/Building-accessible-experiences/](https://cloudscape.design/foundation/core-principles/accessibility/Building-accessible-experiences/)

# **Create Your Account**

We are requesting that you create a separate AWS account for this course so that course resources and spending are kept together. **Creating another account does not guarantee new-customer credits if you have used AWS before. Check the [AWS Free Tier eligibility terms](https://aws.amazon.com/free/) before relying on credits.**

Note: If you previously have an AWS account, you must create your new account with a different email address.

1. Go to [https://aws.amazon.com/](https://aws.amazon.com/) and click “Create account.”  (Note: Amazon changes their buttons and text from time-to-time, so these screenshots may be out of date by the time you see them.)
   ![][image2]

2. You can use any email address you want.

3. Amazon will send you a code. Type this code into the account box. This is a form of authentication called “email-based identification and authentication.”

4. You will now need to create a “root user password.” Make it good and **save it in your password manager.** (Later, we will show you how to make a passkey, which allows you to log into your AWS account without using a password.) If you are not using a password manager, now is a good time to start.

5. You will now need to complete the setup for your account. Due to a growing amount of fraud, it is likely that you will be asked for a phone number, and address, and a credit card. If you have used your phone number or credit card for other AWS accounts, you may not be eligible for a free plan.

6. When we did this signup in November 2026, Amazon hijacked our signup process at this point and invited us to connect our coding agent:

   ![AWS coding agent setup prompt](images/1-codingagent.png)

7. We do **not** want you to use a Coding Agent, so just click the "x". (If you get an error message, as we did the first time, click "reload" `⟳` on your web browser.)



At this point you will have access to the AWS console. Pay attention to the top line:

![AWS console navigation bar](images/1-console-bar.png)

Amazon makes frequent changes to their user interface, so it's a good thing to try out the different elements. The nine dots let you explore different areas. By clicking in the search box and typing a few letters, you can get a list of services, features, and documentation related to what you type. Clicking the square with the arrow in it opens AWS CloudShell, a Linux command line shell in the AWS cloud. It is a useful place for trying things out. **CloudShell is separate from the EC2 instance you will create below; run the lab commands in your instance's terminal.**

Below is another web console. If you look at the right, you'll see that it is logged in as a different user running with a different project. (The user above is Dr. Digital Corpora running in the project **Ctrl Shift Create**; below the user is Simson Garfinkel running in the project **Stack of Dreams**.)


![AWS console home](images/1-consolehome.png)

AWS introduced projects on ***September 16, 2026***, as part of its redesigned getting-started experience for builders.

The rollout centers on faster setup and simpler guardrails for new accounts:

- **One-click project setup:** New sign-ups can start building right away in a project with sensible defaults instead of manual upfront configuration.
- **Streamlined sign-up & org management:** Users can sign in with existing identities (such as Google, GitHub, Apple, or Amazon) and get a managed organization behind the scenes with email invites for teammates.
- **Built-in cost & scope controls:** Projects include spend limits (starting at $20/month) and default single-Region focus to keep early experiments contained. [[1](https://aws.amazon.com/blogs/aws/aws-reimagines-the-getting-started-experience/), [2](https://aws.amazon.com/blogs/aws/aws-builds-new-paths-from-idea-to-app-for-developers/)]

You can read more details in the [AWS reimagines the getting started experience blog post](https://aws.amazon.com/blogs/aws/aws-reimagines-the-getting-started-experience/). [[1](https://aws.amazon.com/blogs/aws/aws-reimagines-the-getting-started-experience/)]

Congratulations! You have created your AWS account



# **Set up Multi-factor**

AWS offers many options for identity and access management (IAM) of its accounts. We recommend that you assign at least two MFA approaches to your account.

Click in the upper-right hand corner on your name. If you are using the new console, you will see something like this:

![AWS account menu with the team option](images/1-account-menu.png)

1. Click where it says "team." This will open up a new interface that lets you see members of your team. You should be the only member. Look in the lower left hand corner and click on your name:

   ![AWS team page with the user menu at lower left](images/1-team-menu.png)

You will see:

![User menu with Manage security and sign-in](images/1-signin-menu.png)

Click on "Manage security and sign-in." You will now be able to change add a recovery email and register a multi-factor authentication device. You should do both.



If you are using the legacy AWS console, click on your account name in the upper right hand corner, then select “Security credentials:”

![][image8]

1. Verify that your Account name and Email address are correct.
2. Copy down your AWS account ID
3. Also copy your “Canonical user ID”
4. Click “Assign MFA device” and add one or more MFA devices.

***Confused about Multi-factor? Ask your questions on [the Lab #1 ed board](https://edstem.org/us/courses/108391/discussion).***

# **Set up spending alerts**

Before launching resources, check your project's spend limit if your console offers one, and review your available credits. A budget alert and a project spend limit are different controls; do not assume an email alert stops resources.

For accounts with access to **Billing and Cost Management**, use [AWS's budget-template instructions](https://docs.aws.amazon.com/cost-management/latest/userguide/budget-templates.html):

1. Open **Billing and Cost Management → Budgets → Create budget**.
2. Choose **Use a template (simplified)**, then **Monthly cost budget**.
3. Give it a name, choose an amount you are comfortable spending, and enter an email address you monitor.
4. Review the notification thresholds, create the budget, and verify that it appears in the budget list.

If your managed project does not expose these billing controls, ask on Ed before continuing. Keep checking actual usage and credit balances during the course.

# **Create an AWS EC2 Instance running Ubuntu 26.04 LTS**

Now we are going to create a micro virtual machine running Ubuntu 26.04 LTS Linux.

**NOTE:** AWS offers many Linux versions to choose from. In this course, we will be using Ubuntu 26.04 LTS exclusively because of its excellent support and the wide number of tutorials available for it.

If you are new to AWS EC2, we recommend you read these pages—but don’t type any commands yet!

* [https://aws.amazon.com/pm/ec2/](https://aws.amazon.com/pm/ec2/)
* [What is Amazon EC2? - Amazon Elastic Compute Cloud](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/concepts.html)
* [AWS Nitro System - Lightweight Hypervisor](https://aws.amazon.com/ec2/nitro/)
* [Manage detailed monitoring for your EC2 instances - Amazon Elastic Compute Cloud](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/manage-detailed-monitoring.html)


1. Type “ec2” into the search box at the top of the AWS console. Select the ★ so that the EC2 button will be added to your dashboard. Then click on the EC2 letters to enter the EC2 console.
   ![][image9]
2. On the EC2 dashboard or the **Instances** page, click **Launch instance** (sometimes labeled **Launch instances**).
   1. Give your instance a name
   2. Select Quick Start / Ubuntu. This should give you **Ubuntu Server 26.04 LTS (HVM), SSD Volume Type**
   3. Select the 64-bit (x86) AMD64 architecture. (You can also select the Arm architecture, but we have only tested with x86)
   4. In “Instance type,” select an AMD64-v3-compatible instance type that is “free tier eligible.” We recommend **t3.micro**, which has 2 virtual CPUs and 1 GiB of memory.
   5. In the **Summary**, leave **Number of instances** set to **1**. A “Free tier eligible” label does not guarantee a zero bill; check your plan, credits, and current pricing.

3. Under **Key pair and AWS service access** (called **Key pair (login)** in older consoles), click **Create new key pair**. This creates an SSH key pair that you can use to log into the server.
   1. Give the keypair a memorable name.
   2. Select ED25519 (\*)
   3. Select .pem as the Private key file format.
   4. Click **Create key pair**. Your browser downloads the `.pem` private key automatically; store it securely. AWS will not let you download it again.
4. **NOTE:** In our example below, you will be logging in using the web-based UI, which uses temporary keys managed by EC2 Instance Connect. You can also use the downloaded private key to log in from your personal computer with the `ssh` command available in macOS, Linux, Windows OpenSSH, or the Windows Subsystem for Linux. We will not be discussing how to use SSH from the command line in this course, but there are many tutorials available online. ***Do not lose or share your `.pem` file!***
5. Select “Create security group” with these options:
   1. “Allow SSH traffic from Anywhere,”
   2. “Allow HTTPS traffic from the Internet,” and
   3. “Allow HTTP traffic from the Internet.”

   Also verify that **Auto-assign public IP** is **Enable**. The browser connection below needs a public IP address and a subnet with Internet connectivity; a new account's default VPC normally provides these settings.

*\*ED25519 refers to a public key encryption algorithm based on elliptic curves and a specific curve known as ED25519. This key is secure against all known cryptographic attacks today, although it is not secure against an attack using a cryptographically relevant quantum computer (CRQC). We will be discussing such computers at the end of this course.*

Your network settings should look like this. Use Ubuntu 26.04 and `t3.micro` as specified above:

![EC2 launch form with default AWS service access off and SSH, HTTPS, and HTTP allowed](images/lab1-review-20261210/1-launch-net.png)

Note: The pale yellow box recommends "setting security group rules to allow access from known IP addresses only." For this lab, we deliberately allow public SSH traffic so that login attempts can be logged; HTTP and HTTPS are used in later labs. Keep password authentication disabled and protect your private key. Public access still carries risk if the SSH server or your configuration has a vulnerability.

6. Finally, AWS may offer to enable Default AWS service access:

![Enable default AWS service access checkbox](./images/1-aws-access.png)

**Do not check this box!** It attaches an AWS-managed default role. For this exercise, leave it off and create your own **EC2_Class_Role** below so you can inspect the role and its policies. If you already enabled default service access, you can replace the attached role using **Actions → Security → Modify IAM role**; you do not need to launch a second instance.

7. Click **Launch instance**: ![Launch instance button](./images/1-launch-btn.png)

If your instance launches successfully, you will see something like this:

![][image12]

Click the instance identifier beginning with `i-` in the success message to go to the control panel for your instance. Use your own identifier; IDs and addresses in screenshots are examples:

![EC2 instance summary](./images/1-instance-view.png)

Note that the above example uses the US-EAST-2B “availability zone.” This means that I need to access this page using the US-EAST-2 console URL:

* [https://us-east-2.console.aws.amazon.com/ec2/home](https://us-east-2.console.aws.amazon.com/ec2/home)

**Please observe that this URL is specific to the AWS us-east-2 region; if you are using a different region, that region will appear in the first part of the URL.** It doesn’t matter which region you use. Here we use us-east-2 because it tends to be a little cheaper than us-east-1.

You can also return to this page by pressing the EC2 button in the command bar and click on the Instances Running button:

 ![][image14]  ->  ![][image15]

8. Click on the instance ID to bring up the detailed control panel for the instance. Wait until its state is **Running**. If a connection fails just after launch, allow the status checks to finish and try again.
9. We want to log into the server. Click the **Connect** button: ![Connect button](./images/1-connect-bar.png)

10. Select **In web browser**, then **Public subnet access / EC2 Instance Connect**. Select your public IPv4 address and verify that **Username** is **ubuntu**. The generic help text may suggest `ec2-user`; that is not the correct user for this Ubuntu AMI. Older consoles have an **EC2 Instance Connect** tab instead:

![EC2 browser connection settings](./images/1-connect-page.png)

11. Click **Connect**: ![Connect button](./images/1-connect-btn.png)

    (Note: if you know how to use SSH, click **In SSH client** (or **SSH client** in older consoles) to get connection instructions. More information is available at [Connect to your Linux instance using an SSH client - Amazon Elastic Compute Cloud](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/connect-linux-inst-ssh.html). You will need the private key that you previously downloaded.)

12. You are now logged in to your VM and at the bash shell prompt. Here is an example terminal session:

![Ubuntu browser terminal after login](./images/1-shell.png)

Notice that the instance thinks that its IP address is 172.31.7.100. That’s the *internal AWS IP address* for this instance. The external, automatically assigned IP address is 13.185.0.89 (shown on the previous screen shot). The user is **ubuntu**, which is the default user on Ubuntu 26.04 installations. The temperature (-273.1C) is just bonkers wrong, and is likely a result of an error in the virtualization layer.

Once you log in, refresh the list of available software packages by typing this command. `apt update` does not install upgrades:

`$` **`sudo apt update`**

Do not type the `$` in the example above; type the command shown in **`bold monospace`** and press Enter. The `$` represents the bash prompt. In our screenshot above, the prompt is actually `ubuntu@ip-172-31-7-100:~$`. In our examples, we abbreviate it to `$`.

# **Getting to know your instance**

Welcome to the Linux command line! You will be spending a lot of time here for the labs. We would like you to learn about some basic commands.

## **ps**

You are logged into your instance as the `ubuntu` user. You can list all of the processes that your user is currently running with this command:

`$` **`ps ux`**

The `u` option means generate a user-oriented output, and the `x` option means list all running processes belonging to the current user, even those that were not started by an interactive prompt.

If you add an `a` option you will list all of the processes currently running. Give it a try:

`$` **`ps aux`**

(Our system has 115 running processes!)

## **lsof**

The `lsof` command lists open files. As the `ubuntu` user, you may see “Permission denied” for processes owned by other users; that is expected. Give it a try:

`$` **`lsof`**

That's a lot of files. Let's restrict it to just the files running under the `ubuntu` user (most of the files are being used by operating system processes owned by the `root` superuser account).

`$` **`lsof -u ubuntu`**

You'll see that many of the files opened have `.so` in their filename, indicating that they are shared object code library files.

## **netstat**

The `netstat` command shows all of the open network connections. However, to run it, you will first need to install it. Before you do that, you need to update the apt database:

`$` **`sudo apt update`**

`$` **`sudo apt install net-tools`**

`$` **`netstat -t`**

## **-h, --help, and man**

Many commands will display help if you run them with a single argument of `-h` or `--help`.

The `man` command prints the manual pages for nearly all commands:

`$` **`man ps`**

`$` **`man lsof`**

`$` **`man netstat`**

`$` **`man man`**

Press **q** to leave a manual page and return to the shell.

## **apt install**

As you saw above, you can use the `apt install` to install additional software.

For many of the labs in this course, you will need to edit text files on the remote Linux instance. The easiest way to do this is by running a character-based `editor` on the server such as `emacs`, `vim`, or `nano`. When you edit these files you will typically need to edit them as the Linux superuser.

**NOTE:** Several programs that you can run on a Windows or Macintosh desktop will allow you to contact directly to your instance without going through the AWS console. For example, you can use the `ssh` program to log into your instance, and programs like `scp` or `WinSCP` to copy files. To use these programs, you will need a copy of your ssh private key that you downloaded above. Or you can make a new ssh key and add the public key to your file `/home/ubuntu/.ssh/authorized_keys` .

**NOTE:** If you are using Microsoft’s Visual Studio Code editor, you can configure it to let you use it to log in to the remote instance and edit files there (see [Remote Development using SSH](https://code.visualstudio.com/docs/remote/ssh)). We recommend against using VSCode or another editor in this manner, as it is important to learn how to edit files directly on your instance. It is also complciated to use these programs to edit files that must be edited as superuser.

The editors `vim` and `nano` are pre-installed in Ubuntu 26.04, and our installer script (below) will install `emacs` on your instance.

`emacs` is a powerful programmer’s editor [developed at MIT in the 1970s](https://www.technologyreview.com/2026/10/20/1145399/emacs-turns-50/). The name “emacs” originally stood for “Editing Macros” but today it stands for “Emacs Makes All Computing Simple.” If you want to learn emacs, you can type `emacs` at the command line and then type control-h followed by the letter `t`. This will start the emacs tutorial. Simson recommends learning `emacs`. Install it with the command `$ sudo apt install emacs`.

`vi` is the visual editor that was developed at Berkeley in the 1970s. It is not as powerful as emacs, but people who learn `vi` first generally do not want to learn emacs. `vim` stands for Vi IMproved; this program was created in 1991. Nobody uses `vi` anymore, but many people call `vim` by the name `vi`. You can run it with either command. We do not recommend learning `vi`, but you will probably stick with it if you already know it. Geoff still uses `vi`.

`nano` is an editor that is easier for beginners to use than either `vi` or `emacs` because it displays a menu along the bottom of the screen explaining what each control character does. If you absolutely need to edit a file and you don’t wish to learn `emacs` or `vi`, you can get by using `nano`. However this editor is highly limiting, so you are advised to learn a more sophisticated editor. Both Simson and Geoff recommend avoiding `nano`.

System software typically needs to be installed by the system administrator account, called the “superuser” in Linux. We use the `sudo` command to accomplish this. The `sudo` command causes the command that follows on the command line to be run using the superuser account.

We will eventually want to use the tool `make`, which lets us build programs automatically. We won’t use it in this lab but will want it later, so let’s install that too:

`$` **`sudo apt install make`**

The `sudo` command means that the command `apt install make` is run as the super user.

# **Clone the course repo and install the e11 command**

We have created a collection of programs, configuration files, and documentation for this course. All of these are stored on GitHub in the CSCI E-11 Course Repo (repository). You can find it here:

[https://github.com/Harvard-CSCI-E-11/course](https://github.com/Harvard-CSCI-E-11/course)

In order to complete the labs, you will need to “clone” this repo into the
`course` directory in the home directory of the **ubuntu** user on your
instance. The checkout will therefore be located at `$HOME/course`.

Ubuntu 26.04 comes with the git client pre-installed, so the only thing you need to do is to type these commands:

`$` **`cd ~`**

`$` **`git clone https://github.com/Harvard-CSCI-E-11/course.git`**

(Note: each command above goes on its own line, and the “.git” at the end of the clone command is optional.)

Here’s what happened when we typed the `clone` command; you will likely see something slightly different:

![Cloning the course repository](./images/1-git-clone.png)

This message is telling you that there are 9217 “objects” in the git repo at GitHub. (There were 1322 when we cloned this repo in December 2025 — there will be more when you clone the repo.) Git works by giving the client a list of all these objects. Your client then downloads the objects that it doesn’t have. In this way, git can quickly download updates during the course if we make changes to the repo. Every version of every file that has ever been used in this course can be found in the Git repo, if you look for them.

# **Run the course installer**

There’s a lot of other software that needs to be installed for CSCI E-11. Rather than making you install it all, we’ve created our own installer program. You can run it with a single command:

**The installer may take 5–10 minutes. Wait for “Installer ran to completion” before continuing.**

`$` **`~/course/etc/install-e11`**

**NOTE:** The `~` (tilde character) is interpreted by the shell to mean your home directory, `/home/ubuntu`. The environment variable `$HOME` means the same thing.

**NOTE:** The installer is intended to be [idempotent](https://en.wikipedia.org/wiki/Idempotence): rerunning setup should leave the same configuration. The Lab 1 exercise creates a practice intruder account, however, so check for that account again if you rerun the installer after removing it.

**NOTE:** At this point we are not going to give you so many details about using the Linux command line. If you need more background on it, please we recommend that you work through the [Bash Tutorial at the W3Schools website](https://www.w3schools.com/bash/index.php).

Once the installer finishes, run the following command:

`$` **`source ~/.bashrc`**

This installer will:

* Refresh the package lists and install prerequisite packages on Ubuntu 26.04. It does not perform a full operating-system upgrade.
* Install the `aws` command (provided by Amazon Web Services)
* Install the `uv` Python package and project manager.
* Install the `e11` command (which we wrote specifically for this course) into the directory `~/.local/bin`.
* Install sample code for each of the labs, which you will find in the
  directories `$HOME/course/lab1` through `$HOME/course/lab8`.

The second command above (the `source` command) updates your `PATH` environment variable to add `$HOME/.local/bin` to your path, so that you can run the `e11` command. (Logging out and logging back in would have the same effect.)

The next time you log in after you run the installer, you will see something that looks like this:

```text
*** System restart required ***
E11 local version: 0.2.2
E11 server version: 0.2.2 (deployed 2025-12-03T17:51:27-0500)
CSCI E-11 Course admin and grader DO NOT HAVE ACCESS to this instance.
               total        used        free      shared  buff/cache   available
Mem:           909Mi       286Mi        76Mi       1.0Mi       642Mi       622Mi
Swap:             0B          0B          0B
```

The “System restart required” indicates that some of the installed software requires that you reboot your instance. You can do this by typing:

`$` **`sudo shutdown -r now`**

Don’t do this now! But you want to do it at some point.

The next two lines indicate the version of the `e11` command running on your instance and the matching version running on [`csci-e-11.org`](http://csci-e-11.org). If these two numbers do not match, you can use the e11 update command to update your version:

`$` **`e11 update`**

The next line indicates that the grader software cannot log into your instance to grade it. You need to give access, which you do with this command:

`$` **`e11 access on`**

The final lines indicate that there is 76 MiB of free memory on this instance, but 622 MiB of available memory. This is possible because 642MiB of the 909MiB available to the operating system is being used by purgable buffers. Labs 3, 4, 5, 6 and 7 all consume memory if you leave their servers running, and in some cases, this will cause problems. You can avoid these problems by shutting down each lab service after you have received a grade. We will give you instructions on how to do this.

The line with “Swap” indicates how much virtual memory is available. By default AWS EC2 instances do not swap, although you can enable it if you wish.

Finally, you can get more information about the `e11` command by typing:

`$` **`man e11`**

# **Get Information about your AWS instance**

Next, we want you to tell us about your AWS account. We are going to do this by having you:

1. Get your public IP address
2. Get your instance ID
3. Enter this information into the `e11` command by using the command **`e11 config`**.
4. Send this information to our AWS S3 bucket by using the command **`e11 register`**.

You can get the public IP address and your InstanceID from the account console. However, we’re going to get them from within the instance.

You can get your IP address with the command:

 `$` **`curl -s https://checkip.amazonaws.com`**

Here is an example:

![][image21]

Once the instance has role credentials, the following command displays its AWS account identity. With EC2 instance-role credentials, the instance ID appears at the end of `UserId` and `Arn`:

`$` **`aws sts get-caller-identity`**

**NOTE:** `aws` is an Amazon-provided command line tool for controlling and interacting with various AWS services. You can run it on your VM (if it is appropriately authorized), on your web shell, and even on your home computer. If you run it on your home computer you must be authenticated using the AWS identity management system.

If you set up your VM to have use common AWS services, you may see a message like this:

![Caller identity using the default AWS role](./images/1-default-sts.png)

This means that your VM is running with the default role. Follow the instructions below to create a new role.

Alternatively, you may see a message like this:

![][image22]

This error message is misleading! It correctly states that the `aws` command has not been configured with your account credentials. But don’t follow its recommendation!

Although you *could* get account credentials from the AWS console and program them into the AWS instance, *doing so would not be secure*, because anyone who gained access to your instance (perhaps by hacking their way into it) would be able to take over your AWS account.

Instead, you will configure that AWS infrastructure so that specific commands executed on your instance are automatically authorized. You will do this by creating an AWS “Role” that has the authorization to execute these commands and then assigning that Role to your instance. (This is called role-based access control, or RBAC.)

For this exercise, assign an EC2 role so the AWS CLI obtains temporary credentials automatically instead of storing long-lived account keys on the VM.

1. In the **instance summary page on the AWS console**, select **Modify IAM Role** from the Security menu under Actions. (Look carefully at the screenshot, because there are other “Security” settings on the page which are not relevant here.)

   Some older IAM screenshots below show `t2.micro` or an older account. They illustrate the IAM controls; keep your Ubuntu 26.04 `t3.micro` instance and use its own ID.

   ![][image23]

2. Select **Create new IAM role** (on the right-hand side).
   ![][image24]

   In the current console, this opens a **Create role** panel. Click **create role in IAM** near the top of that panel to open the full wizard in a new tab. The panel's default Systems Manager and CloudWatch policies are not the policies used in this exercise:

   ![EC2 role creation panel with the create role in IAM link](images/lab1-review-20261210/1-role-panel.png)

We will create a role that supplies temporary credentials to the instance and permits read-only EC2 queries such as **ec2:DescribeInstances**. **sts:GetCallerIdentity** needs credentials, but [does not require a policy granting that action](https://docs.aws.amazon.com/STS/latest/APIReference/API_GetCallerIdentity.html). The two AWS-managed policies below are broad read-only policies used for this exercise, not the minimum permissions needed to display your identity.

3. If the new tab shows the **Roles** list, click **Create role**. If it already shows **Select trusted entity**, continue to the next step:
   ![][image25]
4. Select **AWS Service** as the Trusted Entity type and EC2 as the Use Case and click “Next”:

   ![][image26]

5. On **Add permissions**, keep **Use existing policy** selected if that choice appears. Type “accountmanage” in the search box to find **AWSAccountManagementReadOnlyAccess**, then check the box. Then replace the search text with “ec2read” to find **AmazonEC2ReadOnlyAccess**, and check the box. Both policies remain selected when you change the filter; verify both on the review page.

   **![][image27]**

   **![][image28]**

6. Click the orange “Next” button
7. Give your role the name **EC2_Class_Role**. Notice the JSON Trust Policy that AWS has created for you:
   ![][image29]
8. Click “Create Role” at the bottom:
   ![][image30]
   You now have a role:
   ![][image31]
9. Go back to the **Modify IAM role | EC2** tab. If the **Create role** panel is still open, close it with its **x**:
   ![][image32]
10. Click the button with the arrow in the circle in it to refresh your list of roles:
    ![][image33]
11. Select your role from the pull-down menu:
    ![][image34]
12. Click “Update IAM role” and your role will be added to the running virtual machine!
13. Return to your instance details and verify that **IAM role** shows **EC2_Class_Role**. You can also inspect the **Security** tab:
    ![][image35]

14. Verify that your instance can now run that command:

    `$` **`aws sts get-caller-identity`**

    ![][image36]

    This is a JSON object:

* UserId — This identifies the caller. With EC2 instance-role credentials, the part after the colon is the instance ID.
* Account — This is the AWS account ID, not the instance ID.
* Arn — This is the Amazon Resource Name for the caller identity. The words “assumed-role” and “EC2_Class_Role” show that the command used the role's temporary credentials. Run this command in your EC2 terminal; CloudShell may use a different identity.

15. Log in to [https://csci-e-11.org/](https://csci-e-11.org/) with your Harvard Key and get your `course_key`. When Simson logged in, he saw this:

    ![][image37]

Of course, the details of what you see will be different..

Now you can enter this information into the `e11` command:

16. Run the `e11 config` command from your instance. Below, we run it for Simson. (You can get your instance’s id, and your instance’s public IP address, from the AWS dashboard. *Don’t use the “Web browser IP address seen in the “HARVARD CSCI E-11 Dashboard” as seen in the screenshot here above!)*

    ```console
    ubuntu@sgarfinkelfas:~$ e11 config
    preferred_name: [] Simson Garfinkel
    email: [] sgarfinkel@fas.harvard.edu
    course_key: [] d11f49
    public_ip: [] 3.133.144.134
    instanceId: [] i-051217472c438d44b
    Writing configuration to /home/ubuntu/e11-config.ini:
    [student]
    preferred_name = Simson Garfinkel
    email = sgarfinkel@fas.harvard.edu
    course_key = d11f49
    public_ip = 3.133.144.134
    instanceid = i-051217472c438d44b


    Done!
    ubuntu@sgarfinkelfas:~$
    ```


17. Run the `e11 register` command. Below we run it:

    ```console
    ubuntu@sgarfinkelfas:~$ e11 register
    Attempting to register...
    Registered!
    If you do not receive a message in 60 seconds, check your email address and try again.
    ubuntu@sgarfinkelfas:~$
    ```

    Note: If you made an error when you ran `e11 config`, you will need to run it again!

18. Click **(reload)** on the web page or reload the web page by clicking shift-![][image38]

![][image39]

19. Now, click **check** to see if the dashboard can access your instance. If everything works, you should see it change to:

    ![][image40]

“Access On” means that the dashboard can log into your AWS instance using the `ssh` command. **This access is required to grade your instance.** The course staff can also log into your instance and look around in exceptional cases if you need help.

Some students don’t like the course staff's ability to log into their VMs. If you feel that you don’t want anybody to be able to log in other than you, you can turn off access with the `e11 access` command:

```console
ubuntu@sgarfinkelfas:~$ e11 access off
2025-09-13 08:21:23,335 INFO [e11 __main__.py:70 do_access_off] Revoking access from course admins...
ubuntu@sgarfinkelfas:~$
```

Now if you reload the dashboard and click **check**, you should see:

![][image41]

Be sure to turn access back on before the lab is due, or we will not be able to grade your lab, and you will receive no credit for the assignment.

20. Check your email. You should see something like this:

![][image42]

The dashboard's **email** page also lists course messages. A status of **accepted** means that Amazon SES accepted the message for sending; it does not confirm delivery to your inbox.

# **Modify your system to retain logs for 6 months**

You will configure persistent journal storage and a maximum retention time of 6 months. This is an age limit, not a guarantee that every log will remain for 6 months: disk-space and file-count limits can remove older logs sooner. See the [journald configuration documentation](https://www.freedesktop.org/software/systemd/man/latest/journald.conf.html).

Traditionally Linux systems stored logs in text files in the `/var/log` directory. A program called `syslog` received messages from programs and wrote them to log files according to rules specified in the file `/etc/syslog.conf`. A program called `newsyslog` rotated the log files, compressing or deleting them as necessary. If you search online, you are likely to find many references to this style of logging, and some programs (such as the Apache web server) manually write log files to the `/var/log` directory.

Modern Linux systems use a new logging system called `systemd` and a logging program called `journald`:

* [Wikipedia has a good explanation of what’s going on](https://en.wikipedia.org/wiki/Systemd), and we defer to it.
* We also refer you to this [online tutorial](https://sematext.com/blog/journald-logging-tutorial/).
* And [here is the original blog post](https://docs.google.com/document/u/0/d/1IC9yOXj7j6cdLLxWEBAGRL6wl97tFxgjLUEHIX3MSTs/pub) (updated) explaining the motivation.

The configuration files for systemd are kept in the directory `/etc/systemd`:

```console
[ec2-user@ip-172-31-17-177 ~]$ ls -l  /etc/systemd/
total 64
-rw-r--r--.  1 root root   845 Feb 28  2024 coredump.conf
-rw-r--r--.  1 root root   766 Feb 28  2024 homed.conf
-rw-r--r--.  1 root root  1282 Feb 28  2024 journald.conf
-rw-r--r--.  1 root root  1539 Jun 17 21:20 logind.conf
drwxr-xr-x.  2 root root     6 Jun 17 21:21 network
-rw-r--r--.  1 root root   846 Feb 28  2024 networkd.conf
-rw-r--r--.  1 root root   804 Feb 28  2024 oomd.conf
-rw-r--r--.  1 root root   670 Feb 28  2024 pstore.conf
-rw-r--r--.  1 root root  1398 Jun 17 21:20 resolved.conf
-rw-r--r--.  1 root root   953 Feb 28  2024 sleep.conf
drwxr-xr-x. 21 root root 16384 Nov 22 05:04 system
-rw-r--r--.  1 root root  2080 Jun 17 21:20 system.conf
drwxr-xr-x.  2 root root    28 Nov 22 05:04 system.conf.d
-rw-r--r--.  1 root root   856 Jun 17 21:20 timesyncd.conf
drwxr-xr-x.  5 root root   107 Nov 22 05:02 user
-rw-r--r--.  1 root root  1415 Jun 17 21:20 user.conf
[ec2-user@ip-172-31-17-177 ~]$
```

The configuration file we care about is `/etc/systemd/journald.conf`:

```console
[ec2-user@ip-172-31-17-177 ~]$ cat /etc/systemd/journald.conf
#  This file is part of systemd.
#
#  systemd is free software; you can redistribute it and/or modify it under the
#  terms of the GNU Lesser General Public License as published by the Free
#  Software Foundation; either version 2.1 of the License, or (at your option)
#  any later version.
#
# Entries in this file show the compile time defaults. Local configuration
# should be created by either modifying this file, or by creating "drop-ins" in
# the journald.conf.d/ subdirectory. The latter is generally recommended.
# Defaults can be restored by simply deleting this file and all drop-ins.
#
# Use 'systemd-analyze cat-config systemd/journald.conf' to display the full config.
#
# See journald.conf(5) for details.

[Journal]
#Storage=auto
#Compress=yes
#Seal=yes
#SplitMode=uid
#SyncIntervalSec=5m
#RateLimitIntervalSec=30s
#RateLimitBurst=10000
#SystemMaxUse=
#SystemKeepFree=
#SystemMaxFileSize=
#SystemMaxFiles=100
#RuntimeMaxUse=
#RuntimeKeepFree=
#RuntimeMaxFileSize=
#RuntimeMaxFiles=100
#MaxRetentionSec=
#MaxFileSec=1month
#ForwardToSyslog=no
#ForwardToKMsg=no
#ForwardToConsole=no
#ForwardToWall=yes
#TTYPath=/dev/console
#MaxLevelStore=debug
#MaxLevelSyslog=debug
#MaxLevelKMsg=notice
#MaxLevelConsole=info
#MaxLevelWall=emerg
#LineMax=48K
#ReadKMsg=yes
#Audit=yes
```

As you can see, there are a lot of configuration options!

1. Using the editor of your choice, edit `/etc/systemd/journald.conf`. The listing above is from an older system; Ubuntu 26.04 may show different defaults. Find `#MaxRetentionSec=` or `#MaxRetentionSec=0` and replace the whole line with:

   `MaxRetentionSec=6month`

   Also replace the commented `#Storage=...` line with `Storage=persistent` so logs are stored on disk across reboots. Keep both settings in the `[Journal]` section. For this lab, put the retention setting in `/etc/systemd/journald.conf` because the grader checks that file.


**NOTE 1 — Be sure to remove the "#" at the beginning of the line! That's the comment character. If you don't remove it, the line is ignored.**

**NOTE 2 — Remember, this file must be edited as the superuser, so you will probably use one of the following commands to edit the file:**

   `$` **`sudo nano /etc/systemd/journald.conf`**

   `$` **`sudo vim /etc/systemd/journald.conf`**

   `$` **`sudo emacs /etc/systemd/journald.conf`**

2. Save the file and exit the editor. In `nano`, use **Ctrl-O**, Enter, then **Ctrl-X**. Restart the journal daemon and flush buffered logs to disk:

   `$` **`sudo systemctl restart systemd-journald`**

   `$` **`sudo journalctl --flush`**

   `$` **`systemctl is-active systemd-journald`**

   The final command should print `active`. If systemd warns that a unit file changed on disk after installing software, run `sudo systemctl daemon-reload` and repeat the restart.

Your instance is now configured for persistent logs with a maximum age of 6 months, subject to the journal's space limits.

# **Start Monitoring Your SSH logs**

Your instance is equipped with a server with the Secure Shell program. When you connect to the server in the web console, the AWS console actually uses the SSH program to connect to your server.

The Linux command `last` shows recorded successful logins. On Ubuntu 26.04, first install the package that supplies it:

`$` **`sudo apt install wtmpdb`**

`$` **`last`**

However, `last` does not show failed login attempts. To see SSH logs, use `journalctl` with **`-u ssh`** to select the SSH service:

`$` **`journalctl -u ssh`**

Press **q** if the output opens in a pager. The **`-g`** option searches the message text; `-g sshd` alone does not select every SSH log entry.

If you want to see the invalid user attempts, you can use this command:

`$` **`journalctl -g 'Invalid user'`**

After your computer has been running for a while, you will notice that a lot of people have tried to break into it. But if you don’t see anything at first, that just means you haven’t waited long enough…

The times are in UTC; you can change them to local time by changing the TZ variable. For example:

`$` **`export TZ="America/New_York"`**

![][image43]

For security reasons, `sshd` logs the username but not the attempted password. This is to avoid accidentally logging typos.

Want to learn everything that `journalctl` can do? Type **`man journalctl`**.

This command displays messages containing “Invalid user” from the last two weeks:

`$` **`journalctl  --since "14 days ago" -g 'Invalid user'`**

Note the single quotes versus double quotes. They are different, but in this example, you can use either, as long as you use them in matching pairs! They must be **straight quotes**, as in `"14 days ago"` or `'Invalid user'`, rather than curly quotes such as `“14 days ago”` or `‘Invalid user’`, or backticks such as `` `Invalid user` ``.

Also, notice that **`--since`** has two hyphens in a row, while **`-g`** has a single hyphen.

(If there are no matches, `journalctl` may print `-- No entries --`. If you redirect that output to a file, `wc -l` may count that one status line; it is not an attack.)

Want to learn about systemd time? Type:

`$` **`man systemd.time`**

This command writes the attacks to a file called `attacks.log` (enter it all on one line):

`$` **`journalctl  --since "14 days ago" -g 'Invalid user' > attacks.log`**

Let’s look at how big the file is:

`$` **`ls -l attacks.log`**

`$` **`wc -l attacks.log`**

Let’s look at the first 5 lines:

```console
$ head -5 attacks.log

Jan 25 12:00:03 simsong.csci-e-11.org sshd[620240]: Invalid user csci-e-11-veritas-E11-3.14.68.84 from 137.83.22.241 port 51916
Jan 25 12:35:11 simsong.csci-e-11.org sshd[622193]: Invalid user sammy from 177.11.184.55 port 29669
Jan 25 12:36:32 simsong.csci-e-11.org sshd[622262]: Invalid user steam from 186.13.143.106 port 58872
Jan 25 12:38:54 simsong.csci-e-11.org sshd[622388]: Invalid user ubuntu from 186.13.143.106 port 59646
Jan 25 12:40:48 simsong.csci-e-11.org sshd[622516]: Invalid user deploy from 186.13.143.106 port 35960
```

Let’s look at the last 5 lines:

```console
$ tail -5 attacks.log

Feb 08 08:38:53 simsong.csci-e-11.org sshd[1724137]: Invalid user ubuntu from 121.188.189.5 port 33524
Feb 08 08:38:55 simsong.csci-e-11.org sshd[1724139]: Invalid user pi from 121.188.189.5 port 33675
Feb 08 08:38:57 simsong.csci-e-11.org sshd[1724141]: Invalid user baikal from 121.188.189.5 port 33905
Feb 08 08:42:41 simsong.csci-e-11.org sshd[1724337]: Invalid user user1 from 121.224.115.232 port 32934
Feb 08 11:21:10 simsong.csci-e-11.org sudo[1733127]: ec2-user : TTY=pts/9 ; PWD=/home/ec2-user ; USER=root ; COMMAND=/usr/bin/journalctl -g 'Invalid user'
```

Notice that the last line is not an attack, but rather my `sudo` command, which is also written to the log and contains the text `Invalid user`! To fix that, select the SSH service with `-u ssh`.

Also, we can make the dates easier to read by adding by the `--output=short-full` option.

So now our command looks like this:

```console
$ journalctl -u ssh --output=short-full --since "14 days ago" -g 'Invalid user' > attacks2.log

$ head attacks2.log

Sat 2025-01-25 12:00:03 UTC simsong.csci-e-11.org sshd[620240]: Invalid user csci-e-11-veritas-E11-3.14.68.84 from 137.83.22.241 port 51916
Sat 2025-01-25 12:35:11 UTC simsong.csci-e-11.org sshd[622193]: Invalid user sammy from 177.11.184.55 port 29669
Sat 2025-01-25 12:36:32 UTC simsong.csci-e-11.org sshd[622262]: Invalid user steam from 186.13.143.106 port 58872
Sat 2025-01-25 12:38:54 UTC simsong.csci-e-11.org sshd[622388]: Invalid user ubuntu from 186.13.143.106 port 59646
Sat 2025-01-25 12:40:48 UTC simsong.csci-e-11.org sshd[622516]: Invalid user deploy from 186.13.143.106 port 35960
```

That’s much better!

(Once again, if your server hasn’t been attacked yet, you won’t see any log entries.)

# **Get an A: Find our hack**

We hacked your server when you ran the CSCI E-11 installer: we created a new user and made it trust our SSH key.

To get an A, you will need to find the user and remove it with the **`deluser`** command.

# **Getting Automated Help**

The `e11` command can find basic problems with this lab with this command:

`$` **`e11 check lab1`**

If the command doesn’t work, you can also try:

`$` **`e11 doctor`**

# **Getting Graded**

You can use the e11 command to check your system:

```console
$ e11 check lab1
=== lab1 Results ===
Score: 5.0 / 5.0

-- PASSES --
  ✔ test_autograder_key_present
  ✔ test_journal_retention
  ✔ test_hacker_user_deleted
You got a 5.0/5.0!
Request grading now? [Y]/n: n
Grading not requested.
$
```

You may see more tests!

After a perfect local score, answer **`Request grading now? [Y]/n:`**. Enter, `y`, or `Y` requests remote grading; `n` or `N` leaves the result local. A missing course key produces an error instead; run `e11 config` and `e11 register` before requesting grading. Older installed versions submitted automatically; run `e11 update` to get the confirmation behavior once this change is published.

If you have not enabled access for the grader, you will see a failure like the older example below. Scores and the number of tests may differ:

```console
$ e11 check lab1
=== lab1 Results ===
Score: 3.75 / 5.0

-- PASSES --
  ✔ test_hacker_user_deleted
  ✔ test_no_ssh_on_port_80
  ✔ test_ssh80_service_inactive_and_disabled

-- FAILURES --

✘ test_autograder_key_present: Expected pattern not found: ssh\-ed25519\ AAAAC3NzaC1lZDI1NTE5AAAAIEK/6zvwwWOO\+ui4zbUYN558g\+LKh5N8f3KpoyKKrmoR\ auto\-grader\-do\-not\-delete
----- context -----
    1  ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIFf8CTMuTHq2ak59hMseTqten9v9QI30DUgH+C6Z0Xv4 Seasons
$
```

Older examples also include these retired checks: ~~`test_no_ssh_on_port_80`~~ and ~~`test_ssh80_service_inactive_and_disabled`~~.

If you see that, you need to turn access on for the grader:

`$` **`e11 access on`**

Remember, you can request that the lab be graded at any time using this command:

`$` **`e11 grade lab1`**

Note: If you have not passed all of the tests, we will continue to grade your lab once a day in the 5 days leading up to the assignment being due. After the assignment is due, you can continue to run the `check` command, but you can no longer be graded.

You can run the `grade` command as many times as you want. The highest grade is the one that we will export to Canvas. We will record your highest grade in Canvas the week after the lab is due.

Once you have been graded, you can [**stop** your instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Stop_Start.html) and start it later for Lab 2. Stopping reduces compute charges, but storage can still cost money, and the automatically assigned public IPv4 address can change on restart. Rerun `e11 register` if the dashboard still shows the old address. If you leave the instance running, check your remaining credits and usage charges; a “Free tier eligible” label does not guarantee free operation.

**Do not terminate your instance. If you do, you will need to create a new one, re-run the installer, and redo lab 1 before proceeding to lab 2!**

# **Going Further**

Amazon’s EC2 instances are the basis of many services in Amazon AWS. Beyond spinning up your own virtual machines, many of Amazon's services (such as the [Amazon Relational Database Service](https://aws.amazon.com/rds/)) simply spin up EC2 instances and then install a pre-specified software package.

If you are interested in learning more about your EC2 instance, here are some things to try:

## **Explore the [Instance Metadata Service](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-service.html)**

The instance metadata service is protected with an authentication token. To use it, you first need to get a token:

`$` **`TOKEN=$(curl -X PUT "http://169.254.169.254/latest/api/token" -H "X-aws-ec2-metadata-token-ttl-seconds: 21600")`**

Once you have the token, you can start to explore:

`$` **`curl -H "X-aws-ec2-metadata-token: $TOKEN" http://169.254.169.254/latest/meta-data/`**


## **Learn about SSH Access**

You don’t need to log into the AWS console to access your EC2 instance — you can use the `ssh` client from your Mac or Windows system.

You log into your instance using the SSH protocol. On this Ubuntu AMI, the launch key is stored in `/home/ubuntu/.ssh/authorized_keys`. You can add more keys to this file. (Attackers that break into your system frequently add their own!) The older listing below uses `ec2-user`; your Ubuntu listing will use `ubuntu`:

```console
$ ls -al .ssh
total 28
drwx------.  2 ec2-user ec2-user    71 Jan 14 16:00 ./
drwx------. 13 ec2-user ec2-user 16384 Jan 18 23:33 ../
-rw-------.  1 ec2-user ec2-user    92 Jan 14 02:39 authorized_keys
-rw-------.  1 ec2-user ec2-user   828 Jan 14 16:00 known_hosts
-rw-r--r--.  1 ec2-user ec2-user    92 Jan 14 16:00 known_hosts.old
```

The `known_hosts` file is a list of other servers that this server has contacted with ssh. Do you have one?

Apple has [documentation for using ssh from your computer](https://support.apple.com/zh-sg/guide/mac-help/mchlp1066/mac).

If you are using a Windows computer, we recommend installing [Windows Subsystem for Linux](https://learn.microsoft.com/en-us/windows/wsl/install) and then using the Linux ssh command, which you will need to install. You can do that with these commands:

Install both the ssh client and server:

`$` **`sudo apt install openssh-server`**

This will allow you to remotely access other machines from your Windows computer. If you want to access your Windows computer remotely via SSH, you will need to do some additional work. [This article we found](https://jmmv.dev/2022/02/wsl-ssh-access.html) contains the necessary instructions. s

## **Look behind the curtain**

Interested in building your own version of our server?  Here’s how we did it:

* The CSCI-E-11.ORG domain is hosted with [Amazon’s Route53 service](https://aws.amazon.com/route53/). This makes it easy for us to update the DNS records.
* The emails are sent via Amazon’s [Simple Email Service](https://docs.aws.amazon.com/sdk-for-javascript/v2/developer-guide/ses-examples.html).  If you create your own SES account, you can send an email to pre-registered email addresses. However, to minimize spam, you cannot email arbitrary email addresses (like us emailing to you) without getting approval from an AWS admin. The first time we asked for approval, we were denied! We had to appeal.
* Our “server” is actually a Python function that runs on [Amazon Lambda](https://aws.amazon.com/lambda/) using the Amazon [Serverless Application Model (SAM)](https://aws.amazon.com/serverless/sam/).  (Note: we do *not* use the popular “Serverless” framework from serverless.org.)

You can find the archived Spring 2025 source code for the S3 watching system that receives events and sends emails [here](https://github.com/Harvard-CSCI-E-11/spring25/tree/main/staff/s3watch). You can try standing up your own program to watch your S3 bucket. If you want to send an email, you’ll need to register your email address with SES.

[image1]: <images/1-logo.png>
[image2]: <images/1-create.png>
[image3]: <images/1-signup.png>
[image4]: <images/1-plan.png>
[image5]: <images/1-console.png>
[image6]: <images/1-accountmenu.png>
[image7]: <images/1-budget.png>
[image8]: <images/1-securitymenu.png>
[image9]: <images/1-ec2.png>
[image10]: <images/1-launchform.png>
[image11]: <images/1-launchbutton.png>
[image12]: <images/1-success.png>
[image13]: <images/1-instance.png>
[image14]: <images/1-ec2icon.png>
[image15]: <images/1-running.png>
[image16]: <images/1-controls.png>
[image17]: <images/1-connectform.png>
[image18]: <images/1-connectbutton.png>
[image19]: <images/1-terminal.png>
[image20]: <images/1-clone.png>
[image21]: <images/1-ipaddress.png>
[image22]: <images/1-credentials.png>
[image23]: <images/1-actionsmenu.png>
[image24]: <images/1-rolewarning.png>
[image25]: <images/1-roles.png>
[image26]: <images/1-trustedentity.png>
[image27]: <images/1-accountpolicy.png>
[image28]: <images/1-ec2policy.png>
[image29]: <images/1-roleform.png>
[image30]: <images/1-rolebutton.png>
[image31]: <images/1-rolecreated.png>
[image32]: <images/1-roletab.png>
[image33]: <images/1-refresh.png>
[image34]: <images/1-roleselect.png>
[image35]: <images/1-security.png>
[image36]: <images/1-identity.png>
[image37]: <images/1-dashboard.png>
[image38]: <images/1-reload.png>
[image39]: <images/1-dashboardcheck.png>
[image40]: <images/1-accesson.png>
[image41]: <images/1-accessoff.png>
[image42]: <images/1-email.png>
[image43]: <images/1-attackers.png>
