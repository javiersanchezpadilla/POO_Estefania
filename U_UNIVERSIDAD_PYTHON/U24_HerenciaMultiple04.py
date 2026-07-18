class ReproductorAudio:
    def reproducir_audio(self, archivo):
        print(f"Reproduciendo audio: {archivo}")

class ReproductorVideo:
    def reproducir_video(self, archivo):
        print(f"Reproduciendo video: {archivo}")

class ReproductorMultimedia(ReproductorAudio, ReproductorVideo):
    pass

# Ejemplo de uso
reproductor = ReproductorMultimedia()
reproductor.reproducir_audio("cancion.mp3")
reproductor.reproducir_video("pelicula.mp4")