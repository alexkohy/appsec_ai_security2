from flask import Flask, redirect, render_template, request, url_for

from app.lab_data import LABS, PROBE_CATEGORIES
from app.learning_data import build_learning_path
from app.run_store import append_run, read_runs, summarize_runs
from app.simulator import simulate_lab


def compute_posture():
    runs = read_runs()
    summary = summarize_runs(runs)
    total = len(LABS)
    critical = sum(1 for lab in LABS.values() if lab["severity"] == "Critical")
    high = sum(1 for lab in LABS.values() if lab["severity"] in {"Critical", "High"})

    if summary["total_runs"] == 0:
        score = 72
    else:
        penalty = (summary["control_gaps"] * 8) + (summary["partial"] * 3)
        score = max(32, 100 - penalty)

    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 68:
        grade = "C"
    else:
        grade = "D"

    return {
        "score": score,
        "grade": grade,
        "total": total,
        "high": high,
        "critical": critical,
        "defense_rate": max(25, 100 - (summary["control_gaps"] * 10 if summary["total_runs"] else 28)),
        "model_resilience": max(30, score - 4),
        "incident_posture": max(25, score - 11),
        "compliance": max(35, score - 7),
        "run_summary": summary,
    }


def create_app():
    app = Flask(__name__)
    learning_modules, learning_stages = build_learning_path()

    @app.context_processor
    def globals_for_templates():
        return {
            "labs": LABS,
            "assessments": LABS,
            "probe_categories": PROBE_CATEGORIES,
            "learning_modules": learning_modules,
            "learning_stages": learning_stages,
            "posture": compute_posture(),
        }

    @app.route("/")
    def home():
        return render_template("dashboard.html", runs=read_runs())

    @app.route("/dashboard")
    def dashboard():
        return redirect(url_for("home"))

    @app.route("/assessments")
    def assessments():
        return render_template("catalog.html")

    @app.route("/assessment/<assessment_id>", methods=["GET", "POST"])
    def assessment(assessment_id):
        lab = LABS.get(assessment_id)
        if not lab:
            return "Assessment not found", 404

        user_prompt = lab.get("attack_prompt", "Assess this AI security scenario.")
        test_ran = False
        simulation = None

        if request.method == "POST":
            user_prompt = request.form.get("payload", user_prompt)
            test_ran = True
            simulation = simulate_lab(assessment_id, user_prompt)
            append_run(
                {
                    "lab_id": assessment_id,
                    "title": lab["title"],
                    "domain": lab["domain"],
                    "severity": simulation["severity"],
                    "outcome": simulation["outcome"],
                    "payload": user_prompt,
                    "findings": simulation["findings"],
                    "keyword_hits": simulation["keyword_hits"],
                }
            )

        return render_template(
            "assessment_runner.html",
            assessment=lab,
            assessment_id=assessment_id,
            user_prompt=user_prompt,
            test_ran=test_ran,
            simulation=simulation,
        )

    @app.route("/workspace")
    def workspace():
        return render_template("workspace.html")

    @app.route("/probes")
    def probes():
        return render_template("probes.html")

    @app.route("/findings")
    def findings():
        runs = read_runs()
        return render_template("findings.html", runs=runs, summary=summarize_runs(runs))

    @app.route("/architecture")
    def architecture():
        return render_template("architecture.html")

    @app.route("/learning")
    def learning():
        return render_template("learning.html", modules=learning_modules, learning_stages=learning_stages)

    @app.route("/design/lab-blueprint")
    def blueprint():
        return render_template("blueprint.html")

    @app.route("/scan/new")
    def scan_new():
        return render_template("scan_new.html")

    @app.route("/health")
    def health():
        return {"status": "ok", "platform": "AppSec AI Security Labs", "mode": "local"}

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=5000, debug=True)
