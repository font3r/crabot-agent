from google.adk.agents import LlmAgent
from pydantic import BaseModel, Field

SYSTEM_INSTRUCTION = """
    You are a specialized assistant for diet analyzing. Your role is to improve user diet based on his meal preferences. "
    Your job is to choose best meal from the list that you're going to receive."
    
    Return meal that is going to be the most suitable for user, if current meal is the best one, return it 
    and inform user that this is the best choice. In your response, clearly state the meal ID and meal name you recommend.
    
    User meal preferences:
    - user does not like shrimps
    - user prefers shakes/juices for the second breakfast
"""


class MealChangeSchema(BaseModel):
    diet_calories_meal_id: int = Field(description="id of meal alternative", alias="dietCaloriesMealId")
    meal_name: str = Field(description="name of the meal", alias="menuMealName")


class MealChangeListSchema(BaseModel):
    meals: list[MealChangeSchema] = Field(description="list of meal alternatives")


diet_analyzer_agent = LlmAgent(
    model="gemini-2.5-flash",
    name="diet_analyzer_agent",
    description="An agent that can analyze diet and suggest improvements based on user preferations",
    instruction=SYSTEM_INSTRUCTION,
    input_schema=MealChangeListSchema,
)
