# E11 AWS access

Use your existing staff identity and MFA. The AWS CLI profiles share one
IAM Identity Center login. Each profile requests temporary credentials for a
different permission set in course account `586794483136`.

| Profile | Purpose | Authorization |
| --- | --- | --- |
| `e11-staff` | Existing staff operations | `FAS_Secrets` |
| `e11-deploy` | Release the dashboard and leaderboard | `E11Deploy` requires a separate account assignment |
| `fas` | Existing administrative access, including DNS setup | 1Password credential process, independent of SSO |

Lambda functions continue to use their execution roles. Student sign-in and
grading credentials are separate. Deployers can change what runs under those
roles, so restrict deployment access to trusted release operators.

## Configure the workstation

Keep the existing `[sso-session e11-staff]` section in `~/.aws/config`. On a
new workstation, use `aws configure sso --profile e11-staff` with the staff
access portal URL, session name `e11-staff`, SSO region `us-east-2`, and
registration scope `sso:account:access`. The applications run in `us-east-1`.
Add only missing profile sections.

```ini
[profile e11-staff]
sso_session = e11-staff
sso_account_id = 586794483136
sso_role_name = FAS_Secrets
region = us-east-1

[profile e11-deploy]
sso_session = e11-staff
sso_account_id = 586794483136
sso_role_name = E11Deploy
region = us-east-1
```

No second password or access key is needed. Keep credentials, SSO caches and
the local AWS configuration out of Git.

## Provision access

An administrator in the management account opens IAM Identity Center in
Ohio (`us-east-2`). Under **Permission sets**, create or inspect the custom
`E11Deploy` permission set. Under **AWS accounts**, select the course
account and assign the permission set directly to the intended staff user.
Confirm the assignment succeeds. Keep `FAS_Secrets` unchanged. A profile
entry alone grants no AWS permissions.

For routine releases, limit access to the following resources.

- CloudFormation change sets, events and stack reads for `home-app-stage`,
  `home-app-prod` and `leaderboard`, plus read access to the SAM managed
  artifact stack and use of the serverless transform.
- SAM artifact bucket metadata and object uploads and reads under each
  stack's prefix. Keep student uploads separate.
- Updates to the existing course Lambda functions and read access to the
  resources CloudFormation checks. Scope any role passing to the existing
  function roles and Lambda service. Keep IAM policy editing, DNS changes,
  database administration and infrastructure replacements with an administrator.
- CloudWatch Logs group discovery, creation and retention updates for those
  stacks' Lambda log groups. The release targets enforce 180 days.

## Verify before deploying

From the checkout root, sign in once and check both identities.

```sh
aws sso login --profile e11-staff
aws sts get-caller-identity --profile e11-staff
aws sts get-caller-identity --profile e11-deploy
make -C etc/e11-cli lambda-log-retention-plan AWS_PROFILE=e11-deploy LOG_STACK=home-app-prod
```

Check the account number and look for `AWSReservedSSO_E11Deploy_` in the
deployment ARN. An expired session requires another login. For an access
denial, check the exact account and permission set assignment before changing
policy. The retention plan checks read access only. Confirm a separately
authorized stage release and inspect its stack events and version before
switching production. Stage shares course resources.

These commands publish live changes. Run only the intended release.

```sh
make -C etc/e11-cli/lambda-home stage-vbd DEPLOY_PROFILE=e11-deploy
make -C etc/e11-cli prod-all DEPLOY_PROFILE=e11-deploy
```

The Make targets pass `DEPLOY_PROFILE` to both SAM and log retention.
The SAM command-line option overrides the TOML profile. With no deployment profile
selected, Make defaults to `fas`. To use the previous release path explicitly,
pass `DEPLOY_PROFILE=fas`. Direct SAM invocations still use the TOML settings.
To revoke access remove the account assignment and allow issued sessions to
expire. Removing the local profile alone does not revoke access.

## Public DNS query logging

Use the administrative profile for the public `csci-e-11.org` zone. Review
[Enable DNS Logging](Enable%20DNS%20Logging.md) for permissions, cost, privacy,
reporting and retention. Run these commands from the checkout root.

```sh
export DNS_PROFILE=fas DNS_ACCOUNT_ID=586794483136
export DNS_ZONE_ID=Z05034072HOMXYCK23BRA
make dns-logging-status
```

Check the zone ID against the production SAM configuration if the zone
changes. If status reports disabled, run `make dns-logging-enable` to enable
logging and verify delivery. If enabled, run `make dns-logging-verify` to
check delivery without modifying the destination. Stop on authentication or
account errors.

Expect a Standard CloudWatch Logs group in N. Virginia with 180-day retention.
Look for the unique authoritative query in the verification output. An enabled
configuration alone cannot establish delivery. Query logs include resolver
addresses and student hostnames. Restrict report access accordingly.

## AWS references

- [Shared AWS CLI sessions](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso.html)
- [Account assignments](https://docs.aws.amazon.com/singlesignon/latest/userguide/assignusers.html)
- [SAM configuration precedence](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-config.html)
- [Route 53 public query logging](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/query-logs.html)
