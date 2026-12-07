from agents.evidence_checker import EvidenceChecker

checker = EvidenceChecker()

source_content = """
Reliance Industries Limited was founded by Dhirubhai Ambani.
The company operates in energy, retail and telecommunications.
"""

# Test 1: Evidence available in source
evidence1 = "Reliance Industries Limited was founded by Dhirubhai Ambani."

result1 = checker.check_evidence(evidence1, source_content)

print("\nVALID EVIDENCE TEST:")
print(result1)


# Test 2: Evidence not available in source
evidence2 = "Reliance Industries was founded in 1990."

result2 = checker.check_evidence(evidence2, source_content)

print("\nINVALID EVIDENCE TEST:")
print(result2)