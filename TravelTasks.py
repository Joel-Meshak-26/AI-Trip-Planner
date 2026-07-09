from crewai import Task


def location_task(agent, from_city, destination_city, date_from, date_to):
    return Task(
        description=f"""
        You are a professional travel expert.

        Provide complete travel information in ENGLISH for the following trip.

        Traveling From: {from_city}
        Destination: {destination_city}
        Arrival Date: {date_from}
        Departure Date: {date_to}

        Include:

        • Visa requirements
        • Flight information
        • Transportation options
        • Accommodation recommendations
        • Cost of living
        • Currency information
        • Weather forecast
        • Safety tips
        • Local customs
        • Important travel advice
        • Major local events during the travel period

        IMPORTANT:
        - Respond ONLY in English.
        - Never use French or any other language.
        - Format the response professionally using Markdown.
        """,
        expected_output="""
        A complete travel information report written entirely in English.
        """,
        agent=agent,
        output_file="city_report.md",
    )


def guide_task(agent, destination_city, interests, date_from, date_to):
    return Task(
        description=f"""
        You are a local travel guide.

        Destination:
        {destination_city}

        Travel Dates:
        {date_from} to {date_to}

        User Interests:
        {interests}

        Create a detailed travel guide.

        Include:

        • Top tourist attractions
        • Hidden gems
        • Best restaurants
        • Local street food
        • Cafes
        • Shopping places
        • Museums
        • Adventure activities
        • Nightlife
        • Festivals
        • Photography spots

        IMPORTANT:
        - Respond ONLY in English.
        - Never use French or any other language.
        - Use professional Markdown formatting.
        """,
        expected_output="""
        A detailed travel guide completely written in English.
        """,
        agent=agent,
        output_file="guide_report.md",
    )


def planner_task(context, agent, destination_city, interests, date_from, date_to):
    return Task(
        description=f"""
        You are an expert travel planner.

        Create a complete day-by-day travel itinerary.

        Destination:
        {destination_city}

        Travel Dates:
        {date_from} to {date_to}

        Interests:
        {interests}

        Include:

        # Destination Overview

        # Day 1
        Morning
        Afternoon
        Evening

        # Day 2
        Morning
        Afternoon
        Evening

        Continue for every travel day.

        Also include:

        • Recommended Hotels
        • Restaurants
        • Transportation
        • Estimated Budget
        • Packing Checklist
        • Safety Tips
        • Emergency Contacts
        • Best Time to Visit Attractions
        • Travel Tips

        IMPORTANT:
        - Respond ONLY in English.
        - Never use French or any other language.
        - Use clear headings and professional Markdown formatting.
        """,
        expected_output="""
        A complete professional travel itinerary written entirely in English.
        """,
        context=context,
        agent=agent,
        output_file="travel_plan.md",
    )
