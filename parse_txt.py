import json

def parse_txt():
    data = []
    current_case = {}
    with open('c:/Users/MC/Desktop/HNAN/tramadol_survey_data_full.txt', 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line.startswith('الحالة رقم'):
                if current_case:
                    data.append(current_case)
                current_case = {}
            elif ':' in line and not line.startswith('---'):
                key, val = line.split(':', 1)
                current_case[key.strip()] = val.strip()
        if current_case:
            data.append(current_case)
            
    # Calculate stats
    stats = {
        'Gender': {}, 'Faculty': {}, 'Residence': {}, 
        'UsedTramadol': {}, 'Difficulty': {}, 'Frequency': {},
        'Stress': {}
    }
    
    for row in data:
        stats['Gender'][row.get('الجنس', 'Unknown')] = stats['Gender'].get(row.get('الجنس', 'Unknown'), 0) + 1
        stats['Faculty'][row.get('الكلية', 'Unknown')] = stats['Faculty'].get(row.get('الكلية', 'Unknown'), 0) + 1
        stats['Residence'][row.get('السكن', 'Unknown')] = stats['Residence'].get(row.get('السكن', 'Unknown'), 0) + 1
        stats['UsedTramadol'][row.get('استخدم الترامادول', 'Unknown')] = stats['UsedTramadol'].get(row.get('استخدم الترامادول', 'Unknown'), 0) + 1
        stats['Difficulty'][row.get('سهولة الحصول', 'Unknown')] = stats['Difficulty'].get(row.get('سهولة الحصول', 'Unknown'), 0) + 1
        stats['Frequency'][row.get('التكرار', 'Unknown')] = stats['Frequency'].get(row.get('التكرار', 'Unknown'), 0) + 1
        stats['Stress'][row.get('الضغط الأكاديمي', 'Unknown')] = stats['Stress'].get(row.get('الضغط الأكاديمي', 'Unknown'), 0) + 1
        
    print(json.dumps(stats, indent=2, ensure_ascii=False))

parse_txt()
