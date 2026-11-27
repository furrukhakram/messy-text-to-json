
from pydantic import BaseModel, Field


class Extracted(BaseModel):
    job_title: str | None = Field(
        default=None,
        description="The title or position of the advertised job"
    )

    company_name: str | None = Field(
        default=None,
        description="The name of the hiring company"
    )

    location: str | None = Field(
        default=None,
        description="The city or location of the job"
    )

    experience_years: int | None = Field(
        default=None,
        description="The number of years of experience required"
    )

    salary: str | None = Field(
        default=None,
        description="The salary or salary range offered"
    )

    email: str | None = Field(
        default=None,
        description="The contact email address for applications"
    )
