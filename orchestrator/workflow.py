from agents.requirement_agent import analyze_requirement
from agents.user_story_agent import generate_user_story
from agents.sql_agent import generate_sql
from agents.dashboard_agent import generate_dashboard_recommendations
from agents.brd_agent import generate_brd
from agents.powerbi_agent import generate_powerbi_recommendations

def run_workflow(problem):

    # Step 1
    requirement_output = analyze_requirement(problem)

    # Step 2
    user_story_input = f"""
    Business Problem:
    {problem}

    Requirement Analysis:
    {requirement_output}
    """

    user_story_output = generate_user_story(user_story_input)

    # Step 3
    sql_input = f"""
    Business Problem:
    {problem}

    Requirement Analysis:
    {requirement_output}

    User Stories:
    {user_story_output}
    """

    sql_output = generate_sql(sql_input)

    #step 4
    dashboard_input = f"""
    Business Problem:
    {problem}

    Requirement Analysis:
    {requirement_output}

    User Stories:
    {user_story_output}

    SQL Suggestions:
    {sql_output}
    """

    dashboard_output = generate_dashboard_recommendations(
    dashboard_input
    )

    brd_input = f"""
    Business Problem:
    {problem}

    Requirement Analysis:
    {requirement_output}

    User Stories:
    {user_story_output}

    SQL Suggestions:
    {sql_output}

    Dashboard Recommendations:
    {dashboard_output}
    """

    brd_output = generate_brd(brd_input)

    powerbi_input = f"""
    Business Problem:
    {problem}

    Requirement Analysis:
    {requirement_output}

    Dashboard Recommendations:
    {dashboard_output}
    """

    powerbi_output = generate_powerbi_recommendations(
        powerbi_input
    )
        

    return {
        "requirements": requirement_output,
        "user_stories": user_story_output,
        "sql": sql_output,
        "dashboard": dashboard_output,
        "brd": brd_output,
        "powerbi": powerbi_output
    }