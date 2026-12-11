from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights
from backend import run_travel_agent


# res = tavily_search("Best hotels in India")
# print(res)

# res = search_flights("Plan a 7 day trip from Germany to Australia, a direct flight is not mnadatory")
# print(res)

res = run_travel_agent(user_query = "Plan a complete 7 days India trip from Germany including flights, hotels and sightseeing under 4 lakhs", thread_id= "test_user")
print(res["answer"])