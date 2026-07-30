# Windows Metasploitable3 controlled-lab case study

## Authorization and objective

This exercise assessed an intentionally vulnerable Windows Metasploitable3
virtual machine in a controlled local lab. Testing was limited to the lab host
and was intended to connect reconnaissance, vulnerability validation,
exploitation, and post-exploitation observations without affecting third-party
systems.

This public reconstruction omits operational exploit commands and all target and
operator addresses, MAC addresses, screenshots, account data, and password
hashes. The same activities would require explicit written authorization, a
defined test window, stop conditions, and protected evidence handling outside a
purpose-built lab.

## Assessment path

### 1. Fingerprinting

Local ARP discovery identified the target within the isolated network. A full
TCP SYN scan then combined service-version detection with operating-system
fingerprinting. The host exposed a broad attack surface that included FTP, IIS,
SMB, MySQL, GlassFish, Apache HTTP services, and a Jenkins agent listener.

SMB on TCP port 445 was the most consequential observation. The scan indicated
an older 64-bit Windows Server release, but fingerprinting alone was treated as
a hypothesis rather than proof that exploitation would succeed.

### 2. MS17-010 validation

An MS17-010-specific check was used to test the SMB hypothesis. Its result was
consistent with a Windows Server 2008 R2 SP1 x64 target vulnerable to MS17-010.
This narrowed the controlled test from general service enumeration to one
authorized exploit path.

### 3. Controlled exploitation

The MS17-010 EternalBlue path was exercised once with a reverse session payload.
The target established the expected callback and an interactive Meterpreter
session opened, demonstrating remote code execution in this lab configuration.

The resulting session already ran as `NT AUTHORITY\SYSTEM`, as EternalBlue often
does. No privilege escalation occurred. A subsequent privilege check merely
confirmed the existing security context; it did not raise it.

### 4. Session stabilization

The session was migrated into another running system process to test whether it
could survive termination of the initially exploited process. This was process
migration for session stabilization and post-exploitation, not privilege
escalation: the session was already `SYSTEM` before migration.

Migration into a security-sensitive process also illustrates why defenders
should treat unexpected cross-process execution or injection as a high-priority
signal, even when no new privilege boundary is crossed.

### 5. Credential-access impact

With `SYSTEM` access, local account password hashes were extracted from the lab
host. No values are retained here, and this reconstruction makes no claim that
the hashes were cracked or used elsewhere. Metasploitable3's accounts and hashes
are default synthetic lab data, not credentials belonging to real users.

The exercise nevertheless demonstrated the consequence of privileged remote
code execution: compromise of locally stored authentication material can follow
even when the initial vulnerability has no relationship to the authentication
workflow.

## Defensive observations

| Activity | Observable opportunity | Defensive interpretation |
|---|---|---|
| Local host discovery | ARP requests across the lab segment | Unusual discovery bursts can indicate early reconnaissance |
| Broad TCP SYN and version scan | Connections to many ports in a short interval | A single source systematically probing services warrants triage |
| MS17-010 validation and exploitation | Focused SMB traffic followed by abnormal service behavior | Correlate SMB probing with endpoint instability or unexpected execution |
| Reverse session establishment | New outbound connection immediately after SMB activity | Egress telemetry can expose a callback that an inbound-only view misses |
| Process migration | Unexpected execution inside another system process | Cross-process activity involving security-sensitive processes is high signal |
| Local hash extraction | Privileged access to local credential stores | Credential-access behavior after remote execution indicates major impact |

These are detection opportunities inferred from the observed lab actions, not
claims that a particular monitoring product generated alerts during the
exercise. Effective investigation would correlate network and endpoint timing
rather than rely on any single indicator.

## Remediation priorities

1. Apply the security updates that address MS17-010 and verify patch state, not
   only the reported operating-system version.
2. Disable SMBv1 where it is not explicitly required and remove obsolete systems
   that cannot be supported safely.
3. Restrict TCP port 445 to necessary trust boundaries and prevent workstation
   or server segments from exposing SMB broadly.
4. Constrain outbound traffic so an unexpected reverse connection is blocked or
   made visible.
5. Monitor SMB exploitation patterns, anomalous cross-process activity, and
   access to credential stores as a correlated sequence.
6. Treat confirmed `SYSTEM` code execution as full host compromise: isolate the
   system, preserve evidence, rotate affected credentials, rebuild from a known
   good state, and validate the fix before restoration.

## Limitations

- The target was deliberately vulnerable and does not represent a maintained
  production Windows environment.
- The exercise covered one successful SMB path; it did not compare exploit
  reliability across operating-system builds or patch levels.
- Service banners and OS fingerprints can be incomplete or wrong and require
  corroboration.
- No independent endpoint, IDS, or packet-capture evidence was retained for this
  public reconstruction, so the detection notes are defensive hypotheses rather
  than validated alert rules.
- Credential exposure was demonstrated only with default synthetic lab data;
  no cracking, lateral movement, persistence, or real-user impact was assessed.

## Provenance note

This is a sanitized English reconstruction of Ignacio Pineda's individually
attributed Activity 2 submission, *Explotacion y posexplotacion con Metasploit*,
for the ethical hacking and malware analysis course. It is not derived from the
group Activity 1 submission. The original PDF, screenshots, commands, network
identifiers, class email address, process identifiers, account names, and hashes
are deliberately excluded.
