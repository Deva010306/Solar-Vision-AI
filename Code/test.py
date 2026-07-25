import traceback
try:
    import app
    print('success')
except Exception as e:
    with open('error_out.txt', 'w') as f:
        f.write(traceback.format_exc())
