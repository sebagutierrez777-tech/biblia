import soundfile as sf,numpy as np,sys
from kokoro_onnx import Kokoro
k=Kokoro('kokoro.onnx','voces.bin')
T=["La Palabra de Dios no cambia. Hoy, también nos acompaña en la palma de la mano.",
"Esta es Biblia Multiversión: dieciséis versiones, en cuatro idiomas.",
"Más de dos mil doscientas escenas animadas acompañan cada relato.",
"Estudios, mapas y sermones, para quien enseña y predica.",
"Oración, ayuno y juegos, para toda la congregación.",
"Gratuita, sin publicidad, y hecha con amor para nuestra iglesia.",
"Biblia Multiversión. La Palabra, al alcance de todos."]
for v in ('em_alex','ef_dora'):
    tot=0
    for i,t in enumerate(T):
        ph=k.tokenizer.phonemize(t,'es-419')
        a,sr=k.create(ph,voice=v,speed=.9,is_phonemes=True)
        w=np.where(abs(a)>.01)[0]; a=a[max(0,w[0]-600):w[-1]+3000]
        sf.write(f'{v}_{i}.wav',a,sr); tot+=len(a)/sr; print(v,i,round(len(a)/sr,2),ph if v=='em_alex' else '')
    print(tot)
