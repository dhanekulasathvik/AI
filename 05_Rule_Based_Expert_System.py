# Practical 5: Rule-based expert system / simple logic inference engine.
# Domain: diagnosing common computer-lab workstation problems.

RULES = [
    ({"no_power", "power_cable_unplugged"},
     "Connect the power cable and try switching on the computer."),
    ({"no_internet", "wifi_disabled"},
     "Enable Wi-Fi and reconnect to the network."),
    ({"no_internet", "router_light_red"},
     "Check the router connection or contact the network administrator."),
    ({"computer_slow", "many_apps_open"},
     "Close unused applications and check system resource usage."),
    ({"printer_not_working", "paper_empty"},
     "Load paper into the printer and retry the print job.")
]

def infer(facts):
    facts = set(facts)
    matched = []
    for conditions, advice in RULES:
        if conditions.issubset(facts):
            matched.append(advice)
    return matched

def main():
    print("COMPUTER LAB EXPERT SYSTEM")
    print("Enter symptoms separated by commas.")
    print("Available facts: no_power, power_cable_unplugged, no_internet,")
    print("wifi_disabled, router_light_red, computer_slow, many_apps_open,")
    print("printer_not_working, paper_empty")
    raw = input("Symptoms: ").strip()
    facts = [item.strip() for item in raw.split(",") if item.strip()]
    advice = infer(facts)
    if advice:
        for number, item in enumerate(advice, 1):
            print(f"Rule {number} advice: {item}")
    else:
        print("No rule matched. Check the symptoms or ask the lab administrator.")

if __name__ == "__main__":
    main()
