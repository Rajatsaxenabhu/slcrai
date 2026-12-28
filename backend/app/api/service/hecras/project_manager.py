
import json
from ras_commander import init_ras_project
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from app.conf.logging.hecraslog import logn as log
PROJECT_EXTENSIONS = {
    ".prj",
    ".p01",
    ".g01",
    ".f01",
    ".u01",
    ".rasmap",
}


def discover_project(project_path: str | Path) -> dict[str, Any]:
    """Discover the main HEC-RAS project file."""

    path = Path(project_path).expanduser().resolve()

    if not path.exists():
        raise FileNotFoundError(f"Path not found: {path}")

    if path.is_file():
        if path.suffix.lower() != ".prj":
            raise ValueError("Expected an HEC-RAS .prj file.")
        project_file = path
        project_dir = path.parent

    elif path.is_dir():
        project_dir = path

        candidates = sorted(
            project_dir.glob("*.prj"),
            key=lambda item: item.name.lower(),
        )

        if not candidates:
            raise FileNotFoundError(
                f"No .prj file found in {project_dir}"
            )

        if len(candidates) > 1:
            raise ValueError(
                "Multiple .prj files found. "
                "Provide the exact .prj path."
            )

        project_file = candidates[0]

    else:
        raise ValueError("Unsupported project path.")

    return {
        "project_name": project_file.stem,
        "project_directory": project_dir,
        "project_file": project_file,
    }


def _json_safe(value: Any) -> Any:
    """Convert pandas and Python values into JSON-safe values."""

    if value is None:
        return None

    if hasattr(value, "item"):
        try:
            value = value.item()
        except (ValueError, TypeError):
            pass

    if isinstance(value, Path):
        return str(value)

    if isinstance(value, (datetime,)):
        return value.isoformat()

    try:
        if value != value:
            return None
    except (ValueError, TypeError):
        pass

    if isinstance(value, (str, int, float, bool)):
        return value

    return str(value)


def dataframe_records(dataframe: Any) -> list[dict[str, Any]]:
    """Convert a RAS Commander DataFrame into records."""

    if dataframe is None:
        return []

    if not hasattr(dataframe, "to_dict"):
        return []

    return [
        {
            str(key): _json_safe(value)
            for key, value in record.items()
        }
        for record in dataframe.to_dict(orient="records")
    ]


def initialize_ras_project(
    project_path: str | Path,
    ras_version: str = "6.6",
) -> tuple[Any, dict[str, Any]]:
    """
    Initialize a project through the documented RAS Commander API.

    The installed HEC-RAS executable is not required for every
    file-inspection operation, but executable-dependent operations
    require an appropriate runtime.
    """

    discovered = discover_project(project_path)
    log.info(
        "Initializing HEC-RAS project: %s",
        discovered["project_name"],
    )

    ras_project = init_ras_project(
        str(discovered["project_directory"]),
        ras_version,
    )

    if ras_project is None:
        raise RuntimeError(
            "RAS Commander returned no project object. "
            "Check the installed package version and initialization logs."
        )

    metadata = {
        "project_name": discovered["project_name"],
        "project_directory": str(discovered["project_directory"]),
        "project_file": str(discovered["project_file"]),
        "ras_version_requested": ras_version,
        "initialized_at_utc": datetime.now(
            timezone.utc
        ).isoformat(),
    }

    return ras_project, metadata


def inspect_ras_project(
    ras_project: Any,
    metadata: dict[str, Any],
) -> dict[str, Any]:
    """Extract the project inventory from RAS Commander."""

    dataframe_names = [
        "plan_df",
        "geom_df",
        "flow_df",
        "unsteady_df",
        "boundaries_df",
        "rasmap_df",
        "results_df",
    ]

    inventory = {}
    counts = {}

    for name in dataframe_names:
        dataframe = getattr(ras_project, name, None)

        records = dataframe_records(dataframe)

        inventory[name] = records
        counts[name] = len(records)

    report = {
        "inspection_version": "1.0.0",
        "project": metadata,
        "summary": {
            "plan_count": counts["plan_df"],
            "geometry_count": counts["geom_df"],
            "steady_flow_count": counts["flow_df"],
            "unsteady_flow_count": counts["unsteady_df"],
            "boundary_count": counts["boundaries_df"],
            "rasmap_count": counts["rasmap_df"],
            "result_count": counts["results_df"],
        },
        "inventory": inventory,
        "read_only": True,
    }

    return report


def save_project_report(
    report: dict[str, Any],
    output_path: str | Path,
) -> Path:
    """Write a project inspection report to JSON."""

    output = Path(output_path).expanduser().resolve()
    output.parent.mkdir(parents=True, exist_ok=True)

    temporary = output.with_suffix(output.suffix + ".tmp")

    try:
        temporary.write_text(
            json.dumps(
                report,
                indent=4,
                ensure_ascii=False,
                allow_nan=False,
            ),
            encoding="utf-8",
        )
        temporary.replace(output)

    except Exception:
        temporary.unlink(missing_ok=True)
        raise

    return output


def inspect_project(
    project_path: str | Path,
    ras_version: str = "6.6",
    output_path: str | Path | None = None,
) -> dict[str, Any]:
    """Complete read-only project inspection workflow."""

    ras_project, metadata = initialize_ras_project(
        project_path,
        ras_version,
    )

    report = inspect_ras_project(
        ras_project,
        metadata,
    )

    if output_path:
        report["report_path"] = str(
            save_project_report(report, output_path)
        )

    return report
