import sys
import os
import json

# Add the sibling 'agent' folder to Python module search path
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../agent"))

from fix_agent import fix_code
from datasets import load_dataset

def main():
    # Load first 20 samples from the openai_humaneval dataset
    try:
        dataset = load_dataset("openai_humaneval", split="test[:20]")
    except Exception as e:
        print("Error loading dataset:", e)
        return

    results = []

    for sample in dataset:
        buggy = sample["prompt"]  # buggy Python code
        try:
            fixed = fix_code(buggy)
        except Exception as e:
            fixed = f"Error during fixing: {str(e)}"

        results.append({
            "task_id": sample["task_id"],
            "buggy": buggy,
            "fixed": fixed
        })

    # Save results to JSON in evaluation folder
    output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print(f"Evaluation complete. Results saved to {output_path}")

if __name__ == "__main__":
    main()
