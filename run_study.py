"""Execute the v06 study in a fresh Jupyter kernel, retaining failed outputs."""
import argparse
import os
from pathlib import Path


NOTEBOOK = "team-oversight-fair-calibrated-credit-v06.ipynb"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--timeout", type=int, default=-1,
                        help="Per-cell timeout in seconds; -1 means unlimited")
    args = parser.parse_args()
    data = args.data_dir.expanduser().resolve()
    output = args.output_dir.expanduser().resolve()
    if not data.is_dir():
        parser.error(f"Data directory does not exist: {data}")
    source = Path(__file__).resolve().with_name(NOTEBOOK)
    executed = output / NOTEBOOK.replace(".ipynb", ".executed.ipynb")
    if executed.exists():
        parser.error(f"Executed notebook already exists; choose a fresh output directory: {executed}")

    import nbformat
    from nbclient import NotebookClient

    output.mkdir(parents=True, exist_ok=True)
    notebook = nbformat.read(source, as_version=4)
    for cell in notebook.cells:
        if cell.cell_type == "code":
            cell.outputs = []
            cell.execution_count = None
    env = os.environ.copy()
    env.update(CREDIT_DATA_DIR=str(data), CREDIT_OUTPUT_DIR=str(output),
               MPLBACKEND="Agg")
    client = NotebookClient(notebook, timeout=args.timeout, kernel_name="python3",
                            allow_errors=False,
                            resources={"metadata": {"path": str(output)}})
    try:
        client.execute(env=env)
    finally:
        nbformat.write(notebook, executed)
        print(f"Saved notebook: {executed}")
    archive = output / "fairness_review_capacity_results_v06.zip"
    if not archive.is_file():
        raise RuntimeError("Execution finished without the expected results archive")
    print(f"Completed study: {archive}")


if __name__ == "__main__":
    main()
