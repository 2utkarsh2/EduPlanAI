class ComplianceScoringService:
    def score(self, lesson, evidence, rules):
        bloom_levels = lesson.get("bloom_mapping", {})
        bloom_coverage = int((len([v for v in bloom_levels.values() if v]) / 6) * 100) if bloom_levels else 70
        evidence_factor = min(100, 55 + len(evidence) * 7)
        rule_factor = min(100, 70 + len(rules) * 3)

        return {
            "NEP Alignment": evidence_factor,
            "NCF Alignment": max(70, evidence_factor - 4),
            "Bloom Coverage": max(65, bloom_coverage),
            "Competency-Based Learning": 88,
            "Experiential Learning": 84,
            "Differentiated Instruction": 90 if lesson.get("differentiated_instruction") else 60,
            "Assessment Quality": 86,
            "Estimated Classroom Feasibility": rule_factor,
        }
