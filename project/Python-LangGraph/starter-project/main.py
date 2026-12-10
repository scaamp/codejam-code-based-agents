from argparse import ArgumentParser
from pathlib import Path

from investigator_graph import investigator_graph
from payload import payload


def main():
    parser = ArgumentParser()
    parser.add_argument("--trace", action="store_true", help="Show the graph and each node's state update")
    args = parser.parse_args()

    diagram = investigator_graph.get_graph().draw_mermaid()
    diagram_path = Path(__file__).with_name("investigator_graph.md")
    diagram_path.write_text(f"# Investigation Workflow\n\n```mermaid\n{diagram.rstrip()}\n```\n", encoding="utf-8")
    print(f"Graph diagram saved to: {diagram_path}", flush=True)

    initial_state = {
        "payload": payload,
        "suspect_names": "Sophie Dubois, Marcus Chen, Viktor Petrov",
        "appraisal_result": None,
        "evidence_analysis": None,
        "intelligence_report": None,
        "final_conclusion": None,
        "messages": [],
    }

    if args.trace:
        print("Graph (Mermaid):")
        print(diagram, flush=True)

        result = initial_state.copy()
        for step, updates in enumerate(investigator_graph.stream(initial_state, stream_mode="updates"), start=1):
            for node, update in updates.items():
                result.update(update)
                print(f"[{step}] {node} updated: {', '.join(update)}", flush=True)
    else:
        result = investigator_graph.invoke(initial_state)

    print("\n" + "="*50)
    print("Appraisal Result:")
    print("="*50)
    print(result["appraisal_result"] or "(not set)")

    print("\n" + "="*50)
    print("Evidence Analysis:")
    print("="*50)
    print(result["evidence_analysis"] or "(not set)")

    print("\n" + "="*50)
    print("Intelligence Report:")
    print("="*50)
    print(result["intelligence_report"] or "(not set)")

    print("\n" + "="*50)
    print("Investigation Report:")
    print("="*50)
    print(result["final_conclusion"] or "Investigation completed but no conclusion was reached.")


if __name__ == "__main__":
    main()
