from transformers import AutoTokenizer, AutoModelForCausalLM
import torch
import re
import textwrap

# Load Qwen3-0.6B model and tokenizer
model_name = "Qwen/Qwen3-0.6B"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    device_map="auto",
    dtype=torch.float16  # Use dtype instead of deprecated torch_dtype
)

def normalize_indentation(code: str) -> str:
    """Dedent code, remove extra blank lines, normalize formatting."""
    dedented = textwrap.dedent(code)
    lines = dedented.splitlines()
    lines = [line.rstrip() for line in lines if line.strip()]
    return "\n".join(lines)

def extract_code(text: str, original_code: str) -> str:
    """
    Extract clean Python code from LLM output:
    - Remove backticks and markdown
    - Remove filler comments
    - Preserve print() statements from original code
    - Dedent and normalize
    """
    if not text:
        return original_code

    # Remove everything before 'Fixed code:'
    text = re.sub(r"^.*?Fixed code[:\s]*", "", text, flags=re.IGNORECASE | re.DOTALL)

    # Remove backticks and 'python' labels
    text = re.sub(r"`+", "", text)
    text = re.sub(r"(?i)python", "", text)

    # Remove filler comments like "# your code"
    text = re.sub(r"#\s*your code.*", "", text, flags=re.IGNORECASE)

    # Split lines, remove empty lines
    lines = [ln.rstrip() for ln in text.splitlines() if ln.strip()]

    code = "\n".join(lines)

    # Append missing print statements from original code
    original_prints = re.findall(r"\bprint\s*\([^\)]*\)", original_code)
    for p in original_prints:
        if p not in code:
            code += "\n" + p

    # Dedent and normalize indentation
    code = normalize_indentation(code)
    return code.strip()

def fix_code(buggy_code: str) -> str:
    """
    Generate fixed Python code using LLM.
    """
    prompt = (
        "You are a helpful Python code fixer. Given buggy Python source, "
        "return ONLY the corrected Python code (no markdown, no explanations, no comments). "
        "Keep all print() statements from the original code.\n\n"
        f"Buggy code:\n```python\n{buggy_code}\n```\n"
        "Fixed code (output only the code):\n"
    )

    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
    outputs = model.generate(**inputs, max_new_tokens=512, do_sample=False)
    raw_output = tokenizer.decode(outputs[0], skip_special_tokens=True)

    # Clean up the raw model output
    cleaned_code = extract_code(raw_output, buggy_code)
    return cleaned_code
