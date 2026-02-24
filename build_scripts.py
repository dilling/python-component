import pathlib
import shutil
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent

WIT_DEPS = [
    "-d", "wit/common/proposals/clocks/wit-0.3.0-draft",
    "-d", "wit/common/proposals/random/wit-0.3.0-draft",
    "-d", "wit/common/proposals/filesystem/wit-0.3.0-draft",
    "-d", "wit/common/proposals/io/wit",
    "-d", "wit/common/proposals/sockets/wit-0.3.0-draft",
    "-d", "wit/common/proposals/cli/wit-0.3.0-draft",
    "-d", "wit/common/proposals/http/wit-0.3.0-draft",
    "-d", "wit/evaluators",
]
WORLD = "local:evaluators/evaluators@0.1.0"
WORLD_MODULE = "evaluation_metrics"
BINDINGS_OUT = "generated/evaluators"
COMPONENT_OUT = "dist/evaluators.wasm"


def _run(cmd: list[str]) -> None:
    subprocess.run(cmd, cwd=ROOT, check=True)


def generate_bindings() -> None:
    bindings_path = ROOT / BINDINGS_OUT
    if bindings_path.exists():
        shutil.rmtree(bindings_path)
    bindings_path.mkdir(parents=True, exist_ok=True)

    _run(
        [
            "componentize-py",
            *WIT_DEPS,
            "-w",
            WORLD,
            "--world-module",
            WORLD_MODULE,
            "bindings",
            BINDINGS_OUT,
        ]
    )


def componentize_evaluators() -> None:
    generate_bindings()
    (ROOT / "dist").mkdir(parents=True, exist_ok=True)

    _run(
        [
            "componentize-py",
            *WIT_DEPS,
            "-w",
            WORLD,
            "--world-module",
            WORLD_MODULE,
            "componentize",
            "main",
            "-p",
            ".",
            "-p",
            BINDINGS_OUT,
            "-o",
            COMPONENT_OUT,
        ]
    )
