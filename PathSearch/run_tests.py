"""
Automated Test Runner for Route Finding Search Algorithms
Runs all test files in tests/ against all methods and collects results.
"""

import subprocess
import os
import sys
import csv
import glob

METHODS = ["bfs", "dfs", "gbfs", "astar", "dijk", "ida"]
TESTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tests")
SEARCH_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "search.py")
RESULTS_CSV = os.path.join(os.path.dirname(os.path.abspath(__file__)), "test_results.csv")


def run_single_test(test_file, method):
    """Run search.py with the given test file and method, return parsed output."""
    try:
        env = os.environ.copy()
        env["MPLBACKEND"] = "Agg"  # Non-interactive backend to prevent plt.show() from blocking
        result = subprocess.run(
            [sys.executable, SEARCH_SCRIPT, test_file, method],
            capture_output=True, text=True, timeout=30,
            cwd=os.path.dirname(os.path.abspath(__file__)),
            env=env
        )
        stdout = result.stdout.strip()
        stderr = result.stderr.strip()

        if result.returncode != 0 or not stdout:
            return {
                "goal": "ERROR",
                "nodes": "-",
                "path": stderr if stderr else "No output",
                "status": "ERROR"
            }

        lines = stdout.split("\n")
        # Expected format:
        # <filename> <method>
        # <goal> <number_of_nodes>
        # <path>

        if len(lines) >= 2:
            # Check for "No solution"
            if "No solution" in stdout:
                return {
                    "goal": "-",
                    "nodes": "-",
                    "path": "No solution",
                    "status": "NO_SOLUTION"
                }

            parts = lines[1].strip().split()
            goal = parts[0] if len(parts) >= 1 else "?"
            nodes = parts[1] if len(parts) >= 2 else "?"
            path = lines[2].strip() if len(lines) >= 3 else ""

            return {
                "goal": goal,
                "nodes": nodes,
                "path": path,
                "status": "OK"
            }
        else:
            return {
                "goal": "?",
                "nodes": "?",
                "path": stdout,
                "status": "PARSE_ERROR"
            }

    except subprocess.TimeoutExpired:
        return {
            "goal": "TIMEOUT",
            "nodes": "-",
            "path": "Exceeded 30s",
            "status": "TIMEOUT"
        }
    except Exception as e:
        return {
            "goal": "ERROR",
            "nodes": "-",
            "path": str(e),
            "status": "ERROR"
        }


def main():
    # Find all test files
    test_files = sorted(glob.glob(os.path.join(TESTS_DIR, "test_*.txt")))

    if not test_files:
        print("No test files found in tests/ directory!")
        sys.exit(1)

    print(f"Found {len(test_files)} test files")
    print(f"Methods: {', '.join(m.upper() for m in METHODS)}")
    print("=" * 100)

    all_results = []

    for test_file in test_files:
        test_name = os.path.basename(test_file)
        print(f"\n--- {test_name} ---")

        for method in METHODS:
            result = run_single_test(test_file, method)
            result["test_file"] = test_name
            result["method"] = method.upper()
            all_results.append(result)

            status_icon = "OK" if result["status"] == "OK" else ("--" if result["status"] == "NO_SOLUTION" else "!!")
            print(f"  {method.upper():6s} | {status_icon} | Goal: {result['goal']:>4s} | Nodes: {result['nodes']:>4s} | Path: {result['path']}")

    # Print summary table
    print("\n" + "=" * 100)
    print("SUMMARY TABLE")
    print("=" * 100)
    header = f"{'Test Case':<40s} {'Method':6s} {'Status':10s} {'Goal':>5s} {'Nodes':>6s} {'Path'}"
    print(header)
    print("-" * 100)

    for r in all_results:
        print(f"{r['test_file']:<40s} {r['method']:6s} {r['status']:10s} {r['goal']:>5s} {r['nodes']:>6s} {r['path']}")

    # Save CSV
    with open(RESULTS_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["test_file", "method", "status", "goal", "nodes", "path"])
        writer.writeheader()
        writer.writerows(all_results)

    print(f"\nResults saved to: {RESULTS_CSV}")

    # Stats
    total = len(all_results)
    ok = sum(1 for r in all_results if r["status"] == "OK")
    no_sol = sum(1 for r in all_results if r["status"] == "NO_SOLUTION")
    errors = sum(1 for r in all_results if r["status"] in ("ERROR", "TIMEOUT", "PARSE_ERROR"))

    print(f"\nTotal runs: {total} | Passed: {ok} | No Solution: {no_sol} | Errors: {errors}")


if __name__ == "__main__":
    main()
