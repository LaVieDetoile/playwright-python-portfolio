from __future__ import annotations

from enum import StrEnum


class SauceUser(StrEnum):
    STANDARD = "standard_user"
    LOCKED_OUT = "locked_out_user"
    PROBLEM = "problem_user"
    PERFORMANCE_GLITCH = "performance_glitch_user"
    ERROR = "error_user"
    VISUAL = "visual_user"


SAUCE_PASSWORD = "secret_sauce"
