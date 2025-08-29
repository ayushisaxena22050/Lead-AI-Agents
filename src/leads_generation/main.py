#!/usr/bin/env python
import sys
import warnings
import json
import csv
import re
from datetime import datetime
from leads_generation.crew import LeadsGeneration
from leads_generation.utils import find_competitors

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


import html

def extract_json_from_result(result_text):
    """Extract valid JSON list from the crew result text, even if it contains bad line breaks or control characters"""
    try:
        if isinstance(result_text, (list, dict)):
            return result_text

        result_str = str(result_text)

        # STEP 1: Normalize escaped newlines/carriage returns to JSON-safe \\n
        result_str = result_str.replace('\r\n', '\\n').replace('\n', '\\n').replace('\r', '\\n')

        # STEP 2: Extract JSON-like array
        json_pattern = r'\[\s*{.*?}\s*\]'  # Looks for array of JSON objects
        matches = re.findall(json_pattern, result_str, re.DOTALL)

        if matches:
            cleaned = html.unescape(matches[-1])  # Sometimes stray escape sequences cause failure
            return json.loads(cleaned)

        # STEP 3: Fallback for individual JSON objects
        json_obj_pattern = r'\{.*?\}'
        obj_matches = re.findall(json_obj_pattern, result_str, re.DOTALL)
        objects = []
        for match in obj_matches:
            try:
                cleaned = match.replace('\r\n', '\\n').replace('\n', '\\n').replace('\r', '\\n')
                cleaned = html.unescape(cleaned)
                obj = json.loads(cleaned)
                objects.append(obj)
            except json.JSONDecodeError:
                continue

        return objects if objects else None

    except Exception as e:
        print(f"❌ Error extracting JSON: {e}")
        return None

def export_to_csv(data, industry, location):
    """Export the leads data to a uniquely named CSV file"""
    if not data:
        print("⚠️ No data to export.")
        return None

    filename = f"leads_{industry.lower().replace(' ', '_')}_{location.lower().replace(' ', '_').replace(',', '')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"

    try:
        if isinstance(data, dict):
            data = [data]

        fieldnames = sorted(set(k for record in data if isinstance(record, dict) for k in record.keys()))

        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for record in data:
                clean = {k: json.dumps(v) if isinstance(v, (list, dict)) else str(v or "") for k, v in record.items()}
                writer.writerow(clean)

        print(f"✅ CSV exported to: {filename}")
        return filename
    except Exception as e:
        print(f"❌ CSV export failed: {e}")
        return None


def enrich_with_competitors(data, industry, location):
    print("\n🔍 Enriching leads with competitors...")
    enriched = []

    for lead in data:
        name = lead.get("business_name") or lead.get("name")
        if not name:
            enriched.append(lead)
            continue

        comps = find_competitors(industry, location, exclude_name=name, max_results=2)
        lead["competitor_info"] = "\n".join([f"- {c['name']} ({c['website']})" for c in comps]) if comps else "No strong competitors found nearby"
        enriched.append(lead)

    return enriched


def run():
    print("🚀 Starting Lead Generation Crew...")

    try:
        crew_instance = LeadsGeneration()
        crew = crew_instance.crew()
        result = crew.kickoff()

        print("\n📋 FINAL OUTPUT:\n" + "="*80)
        print(result)

        extracted = extract_json_from_result(result)
        context = crew_instance.get_input_context()

        if extracted:
            enriched = enrich_with_competitors(extracted, context["industry"], context["location"])
            export_to_csv(enriched, context["industry"], context["location"])
        else:
            print("⚠️ Could not extract structured data. Saving raw output...")
            raw_file = f"raw_result_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            with open(raw_file, 'w', encoding='utf-8') as f:
                f.write(str(result))
            print(f"📄 Raw result saved to: {raw_file}")

    except Exception as e:
        print(f"❌ An error occurred: {e}")
        sys.exit(0)  # Prevents `make run` from erroring


def train():
    if len(sys.argv) != 3:
        print("❌ Usage: train <n_iterations:int> <filename:str>")
        sys.exit(1)
    try:
        LeadsGeneration().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2])
    except Exception as e:
        print(f"❌ Training failed: {e}")


def replay():
    if len(sys.argv) != 2:
        print("❌ Usage: replay <task_id:str>")
        sys.exit(1)
    try:
        LeadsGeneration().crew().replay(task_id=sys.argv[1])
    except Exception as e:
        print(f"❌ Replay failed: {e}")


def test():
    if len(sys.argv) != 3:
        print("❌ Usage: test <n_iterations:int> <eval_llm:str>")
        sys.exit(1)
    try:
        LeadsGeneration().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2])
    except Exception as e:
        print(f"❌ Test failed: {e}")


if __name__ == "__main__":
    run()