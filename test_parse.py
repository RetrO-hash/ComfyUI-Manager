import sys
sys.path.append('.')
try:
    from glob.manager_downloader import urlparse
    print('Import successful')
except Exception as e:
    print(f'Error: {e}')
