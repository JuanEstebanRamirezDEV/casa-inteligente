import cv2

def Reconocer():
    confirm = 0
    desconocido = 0
    persona = ''
    detectar = True
    imagePaths = ['Adrian', 'Daniel', 'Eduardo', 'Esteban', 'Irving', 'Oscar', 'Yolanda']
    face_recognizer = cv2.face.LBPHFaceRecognizer_create()
    face_recognizer.read('./reconocimiento_facial/modelorecofamily.xml')
    cap = cv2.VideoCapture(0,cv2.CAP_DSHOW)
    faceClassif = cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_frontalface_default.xml')
    while detectar:
        ret,frame =  cap.read()
        if ret == False: break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        auxFrame = gray.copy()
        faces = faceClassif.detectMultiScale(gray,1.3,5)
        for (x,y,w,h) in faces:
            rostro = auxFrame[y:y+h,x:x+w]
            rostro = cv2.resize(rostro,(150,150),interpolation= cv2.INTER_CUBIC)
            result = face_recognizer.predict(rostro)
            cv2.putText(frame,'{}'.format(result),(x,y-5),1,1.3,(255,255,0),1,cv2.LINE_AA)
            # LBPHFace
            if result[1] < 70:
                cv2.putText(frame,'{}'.format(imagePaths[result[0]]),(x,y-25),2,1.1,(0,255,0),1,cv2.LINE_AA)
                cv2.rectangle(frame, (x,y),(x+w,y+h),(0,255,0),2)
                #print(result[0])
                confirm = confirm + 1
                #print(confirm)
                if confirm == 10:
                    #print('Conocido')
                    persona = result[0]
                    detectar = False
                    cap.release()
                    cv2.destroyAllWindows()
                    return persona
               
            else:
                cv2.putText(frame,'Desconocido',(x,y-20),2,0.8,(0,0,255),1,cv2.LINE_AA)
                cv2.rectangle(frame, (x,y),(x+w,y+h),(0,0,255),2)
                desconocido = desconocido + 1
                #print('Desconocido')
                if desconocido == 20:
                    #print('No jala')
                    detectar = False
                    cap.release()
                    cv2.destroyAllWindows()
                    return 7
        cv2.imshow('frame',frame)      
        k = cv2.waitKey(1)
        if k == 27:
            break
    cap.release()
    cv2.destroyAllWindows()
