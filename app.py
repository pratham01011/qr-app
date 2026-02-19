import base64
import segno as s
import io
from qrcode_artistic import write_artistic
from flask import Flask,render_template,request
app=Flask(__name__)
@app.route("/",methods=["GET","POST"])
def home():
    qr=None    
    color_light=None
    color_dark=None
    qr_base64=None 
    img=None     
    buffer=io.BytesIO()    
    if request.method =="POST":        
        url=request.form.get("url")
        color_textL=request.form.get("color_text_1")
        color_colorL=request.form.get("color1")
        color_textD=request.form.get("color_text_2")
        color_colorD=request.form.get("color2")         
        if color_textL and color_textL.strip():
            color_light=color_textL
        else:
            color_light=color_colorL
        if color_textD and color_textD.strip():
            color_dark=color_textD
        else:
            color_dark=color_colorD
        img=request.files.get("image")        
        if url:                 
            qr=s.make_qr(url,error='h')
            if img and img.filename != '':
                filename=img.filename.lower()
                if filename.endswith(".gif"):
                    kind_t="gif"
                else:
                    kind_t="png"
                write_artistic(qr,background=img,target=buffer,kind=kind_t,scale=8)            
            else:
                qr.save(buffer,kind="png",scale=8,border=2,light=color_light,dark=color_dark)
            buffer.seek(0)            
            qr_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')        
    return render_template("index.html",qr=qr_base64)

if __name__ == "__main__":
    app.run()
