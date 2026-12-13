1.

Now there are two things that you must do immediately:

1. Set up a budget to protect your credit card.
2. Set up multi factor to protect your account.

# **Set a budget**

The very first thing we want you to do is to set a billing alarm so you will be told if you are spending money on that credit card you provided to Amazon.

On the AWS console, type "budget" in the search browser and click on "Billing and Cost Management:"

1. ![image-20261120183824368](/Users/simsong/Library/Application Support/typora-user-images/image-20261120183824368.png)







1. Under “Cost monitor”, under “Budgets status,” click “Setup Required.”
2. Select **Use a template (simplified)** and **zero spend budget.**
3. Give the budget a name and set up email addresses to email when your spending goes over $0.01. We recommend that you provide at least two email addresses, such as a personal email and a work email.
4. Click “Create Budget”

When you are done, you should see a budget in the budget list:

![][image7]

You may wish to create additional budgets.

**NOTE: You will be notified when you exceed your budget, but the billing will not stop! You can configure an AWS policy that will shut down your resources the moment that a budget is exceeded, but we will not be doing that in this course. *It is your responsibility to monitor your AWS usage and keep it within your budget.***

Learn more about AWS budgets here:

* https://aws.amazon.com/aws-cost-management/aws-budgets/faqs/