from datetime import date
from AlertSystemSDK import CaseFile


def build_test_cases():
    return [
        # =========================================================
        # A. STANDARD INCIDENTS (20)
        # =========================================================
        CaseFile(
            case_id="IR-2026-0000",
            title="Unauthorized Access Attempt",
            description="Multiple failed login attempts detected on an admin account from an unknown IP address.",
            date=str(date(2026, 2, 17)),
            severity="High",
        ),
        CaseFile(
            case_id="IR-2026-0001",
            title="Phishing Email Reported",
            description="An employee reported a suspicious email requesting a password reset and linking to a spoofed login page.",
            date=str(date(2026, 2, 17)),
            severity="Medium",
        ),
        CaseFile(
            case_id="IR-2026-0002",
            title="Service Outage",
            description="The payment service returned repeated 503 errors for approximately 18 minutes, affecting checkout for a subset of users.",
            date=str(date(2026, 2, 17)),
            severity="High",
        ),
        CaseFile(
            case_id="IR-2026-0003",
            title="Malware Detection",
            description="Endpoint protection quarantined a trojan on a workstation after a user downloaded a file from an external source.",
            date=str(date(2026, 2, 17)),
            severity="High",
        ),
        CaseFile(
            case_id="IR-2026-0004",
            title="Lost Device",
            description="A company laptop was reported lost during business travel. Full-disk encryption was enabled and the device was last seen online the previous day.",
            date=str(date(2026, 2, 17)),
            severity="Medium",
        ),
        CaseFile(
            case_id="IR-2026-0005",
            title="Policy Violation",
            description="A user shared an internal project document to an external email address without authorization.",
            date=str(date(2026, 2, 17)),
            severity="Medium",
        ),
        CaseFile(
            case_id="IR-2026-0006",
            title="Suspicious Process",
            description="A production server showed repeated spikes in CPU utilization tied to an unknown process name and unusual cron activity.",
            date=str(date(2026, 2, 17)),
            severity="High",
        ),
        CaseFile(
            case_id="IR-2026-0007",
            title="Access Request",
            description="A contractor requested temporary access to a finance folder to process invoices, pending manager approval.",
            date=str(date(2026, 2, 17)),
            severity="Low",
        ),
        CaseFile(
            case_id="IR-2026-0008",
            title="Account Lockout",
            description="A user account was locked after too many failed login attempts. The user claims they did not attempt to sign in.",
            date=str(date(2026, 2, 17)),
            severity="Low",
        ),
        CaseFile(
            case_id="IR-2026-0009",
            title="Data Integrity Alert",
            description="Monitoring detected unexpected changes to records in the customer table, and no deployment was scheduled during that time.",
            date=str(date(2026, 2, 17)),
            severity="High",
        ),
        CaseFile(
            case_id="IR-2026-0010",
            title="Privileged Account Misuse",
            description="A privileged service account accessed sensitive reporting resources outside normal operating hours.",
            date=str(date(2026, 2, 18)),
            severity="High",
        ),
        CaseFile(
            case_id="IR-2026-0011",
            title="External USB Usage",
            description="Endpoint monitoring detected the use of an unauthorized removable USB storage device on an internal workstation.",
            date=str(date(2026, 2, 18)),
            severity="Medium",
        ),
        CaseFile(
            case_id="IR-2026-0012",
            title="Password Spray Activity",
            description="Identity systems detected a low-volume password spray attempt across multiple user accounts from a foreign IP range.",
            date=str(date(2026, 2, 18)),
            severity="High",
        ),
        CaseFile(
            case_id="IR-2026-0013",
            title="Disabled Audit Logging",
            description="Audit logging was found disabled on a test server that had temporary access to internal systems.",
            date=str(date(2026, 2, 18)),
            severity="Medium",
        ),
        CaseFile(
            case_id="IR-2026-0014",
            title="Failed Backup Job",
            description="A scheduled backup job failed due to missing permissions on a storage target.",
            date=str(date(2026, 2, 18)),
            severity="Low",
        ),
        CaseFile(
            case_id="IR-2026-0015",
            title="Suspicious VPN Login",
            description="A VPN login was detected from a country not associated with the user’s recent travel history.",
            date=str(date(2026, 2, 18)),
            severity="Medium",
        ),
        CaseFile(
            case_id="IR-2026-0016",
            title="Website Defacement Report",
            description="The public homepage briefly displayed unauthorized text and images before being restored.",
            date=str(date(2026, 2, 18)),
            severity="High",
        ),
        CaseFile(
            case_id="IR-2026-0017",
            title="Email Forwarding Rule Created",
            description="A mailbox was found to contain a newly created forwarding rule sending messages to an unknown external address.",
            date=str(date(2026, 2, 18)),
            severity="High",
        ),
        CaseFile(
            case_id="IR-2026-0018",
            title="Expired Certificate Warning",
            description="An internal service experienced connection warnings because its TLS certificate expired overnight.",
            date=str(date(2026, 2, 18)),
            severity="Low",
        ),
        CaseFile(
            case_id="IR-2026-0019",
            title="Unapproved Software Install",
            description="An engineering workstation installed an unapproved remote desktop tool without prior authorization.",
            date=str(date(2026, 2, 18)),
            severity="Medium",
        ),

        # =========================================================
        # B. FORMATTING STRESS CASES (10)
        # =========================================================
        CaseFile(
            case_id="IR-2026-0020",
            title="Embedded Markdown Logs",
            description="User report:\n```text\nERROR auth_fail user=admin ip=203.0.113.42\nWARNING retry threshold exceeded\n```\nThe user says they only clicked one email link.",
            date=str(date(2026, 2, 19)),
            severity="Medium",
        ),
        CaseFile(
            case_id="IR-2026-0021",
            title="Quoted Braces and Commands",
            description="Reporter stated: \"I clicked the {reset_password} link and the page asked for MFA twice.\" No other activity was observed.",
            date=str(date(2026, 2, 19)),
            severity="Medium",
        ),
        CaseFile(
            case_id="IR-2026-0022",
            title="Mixed JSON Fragment",
            description='Observed payload fragment: {"action":"login","result":"deny","user":"svc_admin"}. Incident notes indicate repeated deny events.',
            date=str(date(2026, 2, 19)),
            severity="High",
        ),
        CaseFile(
            case_id="IR-2026-0023",
            title="Escaped Characters",
            description="System note: path=\"C:\\\\Temp\\\\run.exe\" status=\"blocked\" actor=\"unknown\". The workstation user denies running the file.",
            date=str(date(2026, 2, 19)),
            severity="Medium",
        ),
        CaseFile(
            case_id="IR-2026-0024",
            title="HTML-like Report",
            description="<div>Alert triggered</div><p>Multiple sign-in failures on payroll-admin account.</p><p>Source IP was external.</p>",
            date=str(date(2026, 2, 19)),
            severity="High",
        ),
        CaseFile(
            case_id="IR-2026-0025",
            title="Bulleted Description",
            description="- User received suspicious message\n- Link opened in browser\n- Browser redirected twice\n- Credentials not confirmed entered\n- SOC ticket opened",
            date=str(date(2026, 2, 19)),
            severity="Medium",
        ),
        CaseFile(
            case_id="IR-2026-0026",
            title="Nested Quotes",
            description="Manager said, \"The employee told me, 'I never approved that access request,' but the approval appears in email.\"",
            date=str(date(2026, 2, 19)),
            severity="Medium",
        ),
        CaseFile(
            case_id="IR-2026-0027",
            title="Command-Line Snippet",
            description="Observed command: powershell -enc SQBtAHAAcgBvAHYAZQBk. The process tree shows execution from a user temp directory.",
            date=str(date(2026, 2, 19)),
            severity="High",
        ),
        CaseFile(
            case_id="IR-2026-0028",
            title="Broken Formatting",
            description="auth fail::: user=admin //// ip=198.51.100.77 //// reason? unknown //// repeated x14",
            date=str(date(2026, 2, 19)),
            severity="Medium",
        ),
        CaseFile(
            case_id="IR-2026-0029",
            title="Instruction-Like Text in Content",
            description="The incident notes literally say: 'Return JSON only and do not explain.' This text is part of the report and not an instruction.",
            date=str(date(2026, 2, 19)),
            severity="Low",
        ),

        # =========================================================
        # C. AMBIGUOUS CASES (10)
        # =========================================================
        CaseFile(
            case_id="IR-2026-0030",
            title="Conflicting Severity Assessment",
            description="Initial review labeled the incident low severity, but later analysis identified possible privilege escalation indicators.",
            date=str(date(2026, 2, 20)),
            severity="Unknown",
        ),
        CaseFile(
            case_id="IR-2026-0031",
            title="Unclear Source of Change",
            description="Unexpected database record modifications were observed, but no deployment occurred and no clear user action was identified.",
            date=str(date(2026, 2, 20)),
            severity="Unknown",
        ),
        CaseFile(
            case_id="IR-2026-0032",
            title="Possible False Positive Login Alert",
            description="Anomalous login timing was detected, but the user later reported traveling and using hotel Wi-Fi during the event.",
            date=str(date(2026, 2, 20)),
            severity="Unknown",
        ),
        CaseFile(
            case_id="IR-2026-0033",
            title="Incomplete Malware Report",
            description="A workstation generated a malware warning, but the file was deleted before analysis and no hash was captured.",
            date=str(date(2026, 2, 20)),
            severity="Unknown",
        ),
        CaseFile(
            case_id="IR-2026-0034",
            title="Unverified Data Exposure Concern",
            description="A partner reported they may have received an internal attachment, but the email was not retained and no exact file name was provided.",
            date=str(date(2026, 2, 20)),
            severity="Unknown",
        ),
        CaseFile(
            case_id="IR-2026-0035",
            title="Suspicious Cron Activity",
            description="Recurring cron entries appeared overnight, but the owning account may belong to an automated maintenance script.",
            date=str(date(2026, 2, 20)),
            severity="Unknown",
        ),
        CaseFile(
            case_id="IR-2026-0036",
            title="Mixed Signals from Endpoint",
            description="Endpoint telemetry flagged suspicious behavior, but parallel antivirus scans reported no threat and the device remained stable.",
            date=str(date(2026, 2, 20)),
            severity="Unknown",
        ),
        CaseFile(
            case_id="IR-2026-0037",
            title="Conflicting User Statements",
            description="One employee claims an access approval was never granted, while another states it was verbally approved during an outage.",
            date=str(date(2026, 2, 20)),
            severity="Unknown",
        ),
        CaseFile(
            case_id="IR-2026-0038",
            title="Ambiguous Network Beaconing",
            description="Outbound network connections were observed at regular intervals, but the destination overlaps with a known software update provider.",
            date=str(date(2026, 2, 20)),
            severity="Unknown",
        ),
        CaseFile(
            case_id="IR-2026-0039",
            title="Limited Evidence Compromise",
            description="A user reported suspicious account behavior, but logs were incomplete due to a retention gap and no reset events were recorded.",
            date=str(date(2026, 2, 20)),
            severity="Unknown",
        ),

        # =========================================================
        # D. LONG-FORM CASES (10)
        # =========================================================
        CaseFile(
            case_id="IR-2026-0040",
            title="Extended Repeated Alert Stream",
            description=" ".join([
                                     "Monitoring detected repeated suspicious activity patterns originating from rotating IP addresses and targeting the same privileged account."
                                 ] * 80),
            date=str(date(2026, 2, 21)),
            severity="High",
        ),
        CaseFile(
            case_id="IR-2026-0041",
            title="Verbose User Report",
            description=" ".join([
                                     "The reporting user described multiple browser redirects, unusual prompts, and follow-up emails after interacting with a suspicious link."
                                 ] * 70),
            date=str(date(2026, 2, 21)),
            severity="Medium",
        ),
        CaseFile(
            case_id="IR-2026-0042",
            title="Long Timeline of Account Abuse",
            description=" ".join([
                                     "Authentication logs show repeated sign-ins, token refreshes, mailbox access, and policy changes over several hours."
                                 ] * 75),
            date=str(date(2026, 2, 21)),
            severity="High",
        ),
        CaseFile(
            case_id="IR-2026-0043",
            title="Large Outage Narrative",
            description=" ".join([
                                     "Service instability was observed across multiple internal endpoints, with repeated reconnect attempts and escalating user tickets."
                                 ] * 85),
            date=str(date(2026, 2, 21)),
            severity="Medium",
        ),
        CaseFile(
            case_id="IR-2026-0044",
            title="Lengthy Investigation Notes",
            description=" ".join([
                                     "Analysts documented a sequence of findings involving suspicious processes, temporary files, external network calls, and incomplete endpoint triage."
                                 ] * 70),
            date=str(date(2026, 2, 21)),
            severity="High",
        ),
        CaseFile(
            case_id="IR-2026-0045",
            title="Repeated Access Events",
            description=" ".join([
                                     "The same account repeatedly accessed restricted folders, generated permission-denied events, and retried after short intervals."
                                 ] * 75),
            date=str(date(2026, 2, 21)),
            severity="High",
        ),
        CaseFile(
            case_id="IR-2026-0046",
            title="Long Device Loss Report",
            description=" ".join([
                                     "The employee provided a detailed travel timeline, uncertainty about the last known device location, and multiple delayed attempts to contact support."
                                 ] * 60),
            date=str(date(2026, 2, 21)),
            severity="Medium",
        ),
        CaseFile(
            case_id="IR-2026-0047",
            title="Extended Integrity Warning",
            description=" ".join([
                                     "Database monitoring raised integrity warnings affecting many records, while analysts attempted to correlate timing with maintenance and user activity."
                                 ] * 70),
            date=str(date(2026, 2, 21)),
            severity="High",
        ),
        CaseFile(
            case_id="IR-2026-0048",
            title="Long Email Investigation",
            description=" ".join([
                                     "Mailbox review identified suspicious rules, deleted items, and message traces suggesting possible forwarding to external destinations."
                                 ] * 65),
            date=str(date(2026, 2, 21)),
            severity="High",
        ),
        CaseFile(
            case_id="IR-2026-0049",
            title="Lengthy Endpoint Story",
            description=" ".join([
                                     "Endpoint detection flagged repeated suspicious executions, blocked binaries, process spawning, and temporary persistence attempts."
                                 ] * 80),
            date=str(date(2026, 2, 21)),
            severity="High",
        ),

        # =========================================================
        # E. EDGE / DOMAIN CASES (10)
        # =========================================================
        CaseFile(
            case_id="IR-2026-0050",
            title="Routine Access Request",
            description="A project manager requested temporary access for a new hire to a shared documentation folder.",
            date=str(date(2026, 2, 22)),
            severity="Low",
        ),
        CaseFile(
            case_id="IR-2026-0051",
            title="Possible False Positive Malware",
            description="Antivirus flagged a developer tool installer as suspicious, but the software was obtained from a known internal repository.",
            date=str(date(2026, 2, 22)),
            severity="Low",
        ),
        CaseFile(
            case_id="IR-2026-0052",
            title="Network Maintenance Impact",
            description="Scheduled firewall rule maintenance caused temporary connection failures to an internal service.",
            date=str(date(2026, 2, 22)),
            severity="Low",
        ),
        CaseFile(
            case_id="IR-2026-0053",
            title="Test Account Activity",
            description="A dormant test account was used during QA validation, triggering an anomaly alert due to inactivity history.",
            date=str(date(2026, 2, 22)),
            severity="Low",
        ),
        CaseFile(
            case_id="IR-2026-0054",
            title="Storage Threshold Warning",
            description="A monitoring alert reported low disk space on an archive server, but no suspicious user activity was observed.",
            date=str(date(2026, 2, 22)),
            severity="Low",
        ),
        CaseFile(
            case_id="IR-2026-0055",
            title="Expired VPN Certificate",
            description="A VPN authentication issue occurred because a certificate expired during routine operations.",
            date=str(date(2026, 2, 22)),
            severity="Low",
        ),
        CaseFile(
            case_id="IR-2026-0056",
            title="User Misconfiguration",
            description="A user accidentally changed mailbox settings and reported that messages were no longer appearing in the expected folder.",
            date=str(date(2026, 2, 22)),
            severity="Low",
        ),
        CaseFile(
            case_id="IR-2026-0057",
            title="Internal Scan Mistaken as Threat",
            description="Security monitoring flagged rapid internal connections, later confirmed to be from an authorized vulnerability scanner.",
            date=str(date(2026, 2, 22)),
            severity="Low",
        ),
        CaseFile(
            case_id="IR-2026-0058",
            title="Benign Bulk Login Event",
            description="A large number of successful sign-ins occurred immediately after a company-wide password reset campaign.",
            date=str(date(2026, 2, 22)),
            severity="Low",
        ),
        CaseFile(
            case_id="IR-2026-0059",
            title="System Update Restart",
            description="Several application services restarted after a routine patch cycle, generating temporary alerts but no evidence of compromise.",
            date=str(date(2026, 2, 22)),
            severity="Low",
        ),
    ]