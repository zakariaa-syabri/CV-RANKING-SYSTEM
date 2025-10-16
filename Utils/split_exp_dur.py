import re
import calendar

# Month mapping for parsing month names
month_map = {}
for i, (full, abbr) in enumerate(zip(calendar.month_name[1:], calendar.month_abbr[1:]), 1):
    month_map[full.lower()] = i
    month_map[abbr.lower()] = i

def parse_date(date_str):
    """Parse a date string into year and month."""
    date_str = date_str.strip()
    if date_str.isdigit() and len(date_str) == 4:  # e.g., "2024"
        return int(date_str), None
    elif '/' in date_str:  # e.g., "07/2024" or "Jul/2024"
        parts = date_str.split('/')
        if len(parts) == 2:
            month_str, year_str = parts
            year = int(year_str)
            if month_str.isdigit():
                month = int(month_str)
                if 1 <= month <= 12:
                    return year, month
                else:
                    raise ValueError(f"Invalid month: {month_str}")
            else:
                month_str_lower = month_str.lower()
                if month_str_lower in month_map:
                    return year, month_map[month_str_lower]
                else:
                    raise ValueError(f"Invalid month name: {month_str}")
        else:
            raise ValueError(f"Invalid date format: {date_str}")
    else:
        raise ValueError(f"Invalid date format: {date_str}")

def process_experiences(text):
    """Process text to extract experiences and calculate durations."""
    lines = text.split('\n')
    experiences = []
    current_experience = []
    
    # Updated regex to handle optional spaces around separators
    date_pattern = r"(\d{2}/\d{4}|[A-Za-z]+/\d{4}|\d{4})\s*(to|-|–|~|/|_)\s*(\d{2}/\d{4}|[A-Za-z]+/\d{4}|\d{4})"
    
    for line in lines:
        match = re.search(date_pattern, line)
        if match:
            if current_experience:
                experiences.append('\n'.join(current_experience))
            current_experience = [line]
        else:
            current_experience.append(line)
    if current_experience:
        experiences.append('\n'.join(current_experience))
    
    result = []
    for exp in experiences:
        first_line = exp.split('\n', 1)[0]
        match = re.search(date_pattern, first_line)
        if not match:
            raise ValueError(f"No date range found in experience: {first_line}")
        
        start_date_str, end_date_str = match.group(1), match.group(3)
        start_year, start_month = parse_date(start_date_str)
        end_year, end_month = parse_date(end_date_str)
        
        # Default to full year if month is not specified
        if start_month is None:
            start_month = 1
        if end_month is None:
            end_month = 12
        
        # Calculate duration in months
        if start_year == end_year:
            duration = end_month - start_month + 1
        else:
            duration = (12 - start_month + 1) + end_month + (end_year - start_year - 1) * 12
        
        result.append((exp, duration))
    
    return result




