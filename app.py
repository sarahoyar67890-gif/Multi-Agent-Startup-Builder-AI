from graph.workflow import build_graph

def main():
    workflow = build_graph()

    print("\n" + "="*50)
    print("🚀 Multi-Agent Startup Builder AI")
    print("="*50 + "\n")

    idea = input("Enter your startup idea: ")

    print("\n⏳ AI Agents are working on your idea...\n")

    result = workflow.invoke({
        "idea": idea,
        "ceo_report": "",
        "market_report": "",
        "branding_report": "",
        "finance_report": "",
        "content_report": "",
        "uiux_report": "",
        "final_report": ""
    })

    print("\n" + "="*50)
    print("✅ FINAL STARTUP REPORT")
    print("="*50)
    print(result["final_report"])

    # Save report to file
    import os
    from datetime import datetime
    os.makedirs("outputs/reports", exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"outputs/reports/startup_report_{timestamp}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(result["final_report"])
    print(f"\n📄 Report saved to: {filename}")


if __name__ == "__main__":
    main()