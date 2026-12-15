import json
import re
import string
import sys
from pathlib import Path

def check(fields):
    title, description, auth, https, cors = fields
    errors = []
    link = re.match(r'\[(.+)\]\((http.*)\)', title)
    if not link:
        errors.append('Title syntax should be "[TITLE](LINK)"')
    elif link[1].upper().endswith(' API'):
        errors.append('Title should not end with "... API". Every entry is an API here!')
    if description[0].upper() != description[0]:
        errors.append('first character of description is not capitalized')
    if description[-1] in string.punctuation.replace('(', '').replace(')', ''):
        errors.append(f'description should not end with {description[-1]}')
    if len(description) > 100:
        errors.append(f'description should not exceed 100 characters (currently {len(description)})')
    if auth != 'No' and not (auth.startswith('`') and auth.endswith('`')):
        errors.append('auth value is not enclosed with `backticks`')
    for value, allowed, label in [(auth.replace('`', ''), ['apiKey','OAuth','X-Mashape-Key','User-Agent','No'], 'Auth'),
                                  (https, ['Yes','No'], 'HTTPS'), (cors, ['Yes','No','Unknown'], 'CORS')]:
        if value not in allowed:
            actual = auth if label == 'Auth' else value
            errors.append(f'{actual} is not a valid {label} option')
    return [f'(L001) {message}' for message in errors]

if __name__ == '__main__':
    try:
        fields = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
        if not isinstance(fields, list) or len(fields) != 5 or not all(isinstance(v,str) for v in fields) or not fields[1]:
            raise ValueError()
        print(json.dumps(check(fields), ensure_ascii=True))
    except (OSError, ValueError, IndexError):
        print('Expected a JSON file with five strings and a nonempty description.', file=sys.stderr)
        sys.exit(2)

