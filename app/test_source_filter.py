from tools.source_filter import SourceFilter

checker = SourceFilter()

# Official company website
result1 = checker.evaluate_source(
    "https://www.ril.com/"
)

print("\nOFFICIAL SOURCE TEST:")
print(result1)


# Unknown website
result2 = checker.evaluate_source(
    "https://randomblogexample.com/reliance"
)

print("\nUNKNOWN SOURCE TEST:")
print(result2)


# Financial news website
result3 = checker.evaluate_source(
    "https://www.reuters.com/"
)

print("\nNEWS SOURCE TEST:")
print(result3)