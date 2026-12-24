from backplane import create_app

backplane = create_app()

if __name__ == '__main__':
    import os
    # the Flask debugger lets anyone who can reach it run code, so only use it locally
    debug = os.environ.get('BACKPLANE_DEBUG') == '1'
    backplane.run(debug=debug)