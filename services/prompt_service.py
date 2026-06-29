from pathlib import Path


class PromptService:
    def __init__(self, prompt_dir):
        self.prompt_dir = Path(prompt_dir)

    def lesson_prompt(self, form_data, rules, evidence):
        template = (self.prompt_dir / "lesson_plan.txt").read_text(encoding="utf-8")
        return template.format(
            form_data=form_data,
            rules=rules,
            evidence=evidence,
        )
