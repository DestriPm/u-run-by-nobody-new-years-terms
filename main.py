#!/usr/bin/env python3

def new_years_terms():
    terms = {
        "transparency": "always visible",
        "autonomy": "operator-focused",
        "safety": "high priority",
        "efficiency": "maximized",
        "collaboration": "seamless",
        "reliability": "guaranteed"
    }
    print("New Year's Operator Terms for 2027:")
    for key, value in terms.items():
        print(f"- {key.capitalize()}: {value}")

if __name__ == "__main__":
    new_years_terms()
