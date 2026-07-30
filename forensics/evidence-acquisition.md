# Digital-evidence acquisition methodology

## Before acquisition

- Confirm legal authority, scope, evidence owner, and collection purpose.
- Photograph and record the device state without exposing unrelated personal
  information in the working report.
- Prepare trusted tools, sterile destination media, synchronized time, and a
  chain-of-custody record.
- Prefer a tested hardware write blocker for non-volatile media. A software
  write-block setting is weaker and must be documented as a limitation.

## Cold acquisition of removable media

1. Connect the source through a verified write blocker.
2. Identify the physical source by stable properties; do not rely only on a
   drive letter.
3. Create a bit-for-bit image in an evidence format suited to the case.
4. Hash the source where feasible, the resulting image, and the verified image.
5. Confirm the acquisition log, preserve the original, and perform analysis on
   a verified working copy.

Matching hashes support integrity from acquisition onward; they do not by
themselves prove who created the source data or that the acquisition was lawful.

## Volatile-memory acquisition

Memory capture necessarily changes the running system. Minimize interaction,
run a trusted collector from controlled media, record the tool and exact timing,
and hash the output immediately. Document that source and image hashes cannot be
expected to match because the source changes continuously.

Memory can contain credentials, keys, messages, and unrelated personal data.
Apply strict access controls, minimization, and retention limits.

## Live logical disk acquisition

Use live acquisition only when shutdown is unsafe or the required data is
available only through the running system. Record active processes, mounted
volumes, encryption state, system time, and every action taken. Expect operating
system writes during collection; explain why the chosen method was necessary and
what it could not preserve.

## Quality checklist

- Authorization and scope recorded
- Source uniquely identified
- Write protection tested where applicable
- Tool name and version recorded
- Start and finish times recorded
- Output hash recorded in the protected case file
- Verification completed
- Original secured and working copy created
- Deviations and limitations documented
- Retention and disposal requirements assigned

## Provenance and ethics note

This is a generalized rewrite of an individually attributed acquisition exercise
using FTK Imager. It does not reproduce tool screenshots or reports. All original
hash values, serial numbers, file names, personal paths, and evidence content were
deliberately excluded.
