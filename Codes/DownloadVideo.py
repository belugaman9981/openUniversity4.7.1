import requests as req, os, time



def getVideoContent(url, path):
    # download to path
    if not os.path.exists(path):
        os.mkdir(path)
        
    start    = time.time()
    response = req.get(url, stream=True)
    size     = 0
    piece    = 1024
    total    = int(response.headers.get('content-length'))
    
    try:
        if response.status_code == 200:
            print("Downloading... Size: {size:.2f} mb".format(size= total / piece / 1024))
        
        with open(path, 'wb') as f:
            for data in response.iter_content(chunk_size= piece):
                f.write(data)
                size + len(data)
            
    except:
        print("Download interrupted.")
    
    
    
if __name__ == '__main__':
    url  = "http://flv0.bn.netease.com/6a90b6ebc87ba0f832914ec9ffaa7c72288da03c0c5a47903603720db9bae2878e24efe72a1545fdffe85ee8dd6480e000282303246a67f490acb5ccdc19ace62b5e2ee57ad3c76411d95814dd2c461bb1c410fdd7a96604874a71a0f2d581fa353ec83a8e451d8901d73b6c924a2c8a65e53c9659a39a70.mp4"
    path = r"E:\MATTHEW\Matthew's Python Codes\openUniversity\Python 3\openUniversity4.7.1"
    
    getVideoContent(url, path)
    
