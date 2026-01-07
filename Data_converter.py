import json
import os
import sys

def detect_json_structure(data):
    """
    Detect the structure of JSON data and identify potential input/output fields.
    Returns a tuple: (structure_type, key_mappings)
    """
    # Handle both single object and list of objects
    if isinstance(data, dict):
        sample = data
    elif isinstance(data, list) and len(data) > 0:
        sample = data[0]
    else:
        return None, None
    
    # Common field name patterns for input/output
    input_patterns = [
        'input', 'instruction', 'question', 'query', 'prompt', 
        'text', 'context', 'Input', 'Instruction', 'Question'
    ]
    output_patterns = [
        'output', 'response', 'answer', 'completion', 'reply', 
        'result', 'Output', 'Response', 'Answer'
    ]
    
    # Detect input field
    input_key = None
    for pattern in input_patterns:
        if pattern in sample:
            input_key = pattern
            break
    
    # Detect output field
    output_key = None
    for pattern in output_patterns:
        if pattern in sample:
            output_key = pattern
            break
    
    return input_key, output_key


def convert_to_standard_format(data, input_key=None, output_key=None):
    """
    Convert any JSON format to standard Input/Output format.
    """
    # Handle both single object and list of objects
    if isinstance(data, dict):
        data = [data]
    
    # If keys are not provided, try to detect them
    if input_key is None or output_key is None:
        detected_input, detected_output = detect_json_structure(data)
        input_key = input_key or detected_input
        output_key = output_key or detected_output
    
    # Check if detection was successful
    if input_key is None or output_key is None:
        print("\n❌ Error: Could not automatically detect input/output fields.")
        print(f"Available fields in your JSON: {list(data[0].keys())}")
        print("\nPlease specify the field names manually.")
        return None, None, None
    
    # Convert to standard format
    converted = []
    for item in data:
        if input_key in item and output_key in item:
            new_item = {
                "Input": item[input_key],
                "Output": item[output_key]
            }
            converted.append(new_item)
        else:
            print(f"⚠️ Warning: Skipping item missing required fields: {item}")
    
    return converted, input_key, output_key


def display_sample(data, count=3):
    """Display sample entries from the data."""
    print("\n📋 Sample entries from converted data:")
    print("=" * 60)
    for i, item in enumerate(data[:count], 1):
        print(f"\nEntry {i}:")
        print(f"Input:  {item['Input'][:100]}{'...' if len(item['Input']) > 100 else ''}")
        print(f"Output: {item['Output'][:100]}{'...' if len(item['Output']) > 100 else ''}")
    print("=" * 60)


def main():
    print("\n" + "="*60)
    print("🔄 JSON DATA CONVERTER")
    print("Convert any JSON format to Input/Output format")
    print("="*60)
    
    # Get input file
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
    else:
        input_file = input("\n📂 Enter input JSON filename (default: original.json): ").strip()
        if not input_file:
            input_file = "original.json"
    
    # Check if file exists
    if not os.path.exists(input_file):
        print(f"\n❌ Error: File '{input_file}' not found!")
        print("\nAvailable files in current directory:")
        json_files = [f for f in os.listdir('.') if f.endswith('.json')]
        for f in json_files:
            print(f"  - {f}")
        return
    
    # Load the JSON file
    try:
        with open(input_file, "r", encoding="utf-8") as f:
            data = json.load(f)
        print(f"\n✅ Successfully loaded '{input_file}'")
        
        # Handle both single object and list
        if isinstance(data, dict):
            print(f"📊 Found: 1 entry (single object)")
        elif isinstance(data, list):
            print(f"📊 Found: {len(data)} entries")
        else:
            print("❌ Error: Unexpected JSON structure")
            return
            
    except json.JSONDecodeError as e:
        print(f"\n❌ Error: Invalid JSON file - {e}")
        return
    except Exception as e:
        print(f"\n❌ Error reading file: {e}")
        return
    
    # Display structure info
    sample = data if isinstance(data, dict) else data[0]
    print(f"\n🔍 Detected fields in your JSON:")
    for key in sample.keys():
        print(f"  - {key}")
    
    # Ask user for manual mapping or auto-detect
    print("\n" + "="*60)
    choice = input("Do you want to specify field names manually? (y/N): ").strip().lower()
    
    if choice == 'y':
        print("\nPlease specify the field names:")
        input_key = input("  Input field name (e.g., 'question', 'instruction'): ").strip()
        output_key = input("  Output field name (e.g., 'answer', 'response'): ").strip()
        
        if not input_key or not output_key:
            print("❌ Error: Both field names are required!")
            return
    else:
        input_key, output_key = None, None
    
    # Convert the data
    print("\n⚙️ Converting data...")
    converted, detected_input, detected_output = convert_to_standard_format(
        data, input_key, output_key
    )
    
    if converted is None:
        return
    
    print(f"\n✅ Conversion successful!")
    print(f"   Mapped: '{detected_input}' → 'Input'")
    print(f"   Mapped: '{detected_output}' → 'Output'")
    print(f"   Converted: {len(converted)} entries")
    
    # Display sample
    display_sample(converted)
    
    # Get output filename
    output_file = input("\n💾 Enter output filename (default: data.json): ").strip()
    if not output_file:
        output_file = "data.json"
    
    # Ensure .json extension
    if not output_file.endswith('.json'):
        output_file += '.json'
    
    # Save converted data
    try:
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(converted, f, ensure_ascii=False, indent=2)
        print(f"\n✅ Successfully saved as '{output_file}'")
        print(f"📁 File size: {os.path.getsize(output_file)} bytes")
    except Exception as e:
        print(f"\n❌ Error saving file: {e}")
        return
    
    print("\n" + "="*60)
    print("🎉 CONVERSION COMPLETE!")
    print("="*60)
    print(f"\nYour converted data is ready to use for fine-tuning!")
    print(f"Next steps:")
    print(f"  1. Upload '{output_file}' to your training environment")
    print(f"  2. Update the dataset path in fine_tune.ipynb")
    print(f"  3. Start fine-tuning your model")
    print("\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️ Process interrupted by user")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")