rule Suspicious_Email_Heuristic_Indicators
{
    meta:
        description = "Heuristic starter for reviewing saved email text; not a malware signature"
        author = "Surya Singh Chauhan - research demonstration"
        scope = "Authorized defensive scanning of saved .eml text only"
        warning = "May produce false positives; does not detect AI or prove relationship abuse"

    strings:
        $header_from = "From:" nocase
        $header_to = "To:" nocase
        $header_subject = "Subject:" nocase
        $urgency1 = "urgent action" nocase
        $urgency2 = "verify your account" nocase
        $urgency3 = "unusual sign-in" nocase
        $credential1 = "confirm your password" nocase
        $credential2 = "account suspended" nocase
        $link1 = "https://" nocase
    condition:
        all of ($header_*) and
        2 of ($urgency*, $credential*) and
        $link1
}
