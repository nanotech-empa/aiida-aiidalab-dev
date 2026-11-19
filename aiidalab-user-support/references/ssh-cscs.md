# SSH, MFA, CSCS, and Daint

Never read or reproduce `~/.ssh/cscs-key`. Never ask a user to paste a private key. Inspect only existence, owner, and mode.

## Checks

The historically expected key path is `/home/jovyan/.ssh/cscs-key`; verify the maintained Empa Setup configuration before changing it.

```bash
ls -l /home/jovyan/.ssh/cscs-key
ssh -G daint.alps.cscs.ch | sed -n '/^hostname /p;/^user /p;/^proxyjump /p;/^identityfile /p'
verdi computer test <COMPUTER_LABEL>
```

The private key should normally be owner-only (`0600`). Use `chmod 600` only after verifying file and ownership. Current Daint routing historically uses `ela.cscs.ch` as jump host; prefer generation by Empa Setup over manual edits.

## Decision sequence

1. Check validity through the current CSCS procedure.
2. Check file mode without reading the key.
3. Inspect resolved host, user, jump host, and identity path.
4. Run the AiiDA computer test and retain the exact error.
5. Check CSCS incidents, announcements, and scheduled events.
6. If several users fail together, prioritize a service incident over simultaneous key replacement.

Change one layer at a time. Do not combine regeneration, replay, and computer reconfiguration.

First identify the actual selected Computer UUID and transport from the process
or app. An old imported source Computer without local AuthInfo does not prove
that the configured submission Computer has lost access. Matching labels or
hostnames are insufficient. Apply CSCS certificate advice only to the actual
CSCS route; diagnose other SSH sites on their own evidence. For a network
timeout, check routing/VPN separately from authentication before calling the
service unavailable.

## Mutable history

Slack records legacy keys, MFA, short and seven-day certificates, a new SSH service, and browser/device login. These procedures conflict because they belong to different periods. Never present a historical recipe as current policy.

Allocation labels, computer labels, uenvs, code registrations, and scratch paths also change. In April 2026 the Daint scratch root moved from `/ritom/scratch/cscs/` to `/capstor/scratch/cscs/`; use the maintained configuration now, not the old migration script.
