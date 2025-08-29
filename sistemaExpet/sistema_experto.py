import clips


class SistemaExpertoGPU:
    """Sistema experto para recomendación de GPUs basado en reglas CLIPS"""
    
    def __init__(self):
        self.expert = clips.Environment()
        self._configurar_sistema()
    
    def _configurar_sistema(self):
        """Configura los templates y reglas del sistema experto"""
        
        # Templates
        self.expert.build('(deftemplate usuario (slot uso (type STRING)) (slot presupuesto (type STRING)) (slot resolucion (type STRING)))')
        self.expert.build('(deftemplate recomendacion (slot gpu (type STRING)))')
        
        # Reglas Gaming
        # Presupuesto bajo
        self.expert.build('(defrule gaming-bajo-1080p (usuario (uso "gaming") (presupuesto "bajo") (resolucion "1080p")) => (assert (recomendacion (gpu "RX 6500 XT o GTX 1650"))))')
        self.expert.build('(defrule gaming-bajo-2k (usuario (uso "gaming") (presupuesto "bajo") (resolucion "2k")) => (assert (recomendacion (gpu "RX 6600 o ARC A750"))))')
        self.expert.build('(defrule gaming-bajo-4k (usuario (uso "gaming") (presupuesto "bajo") (resolucion "4k")) => (assert (recomendacion (gpu "Limitado: RTX 3050 o RX 6600 (ajustar calidad)"))))')
        
        # Presupuesto medio
        self.expert.build('(defrule gaming-medio-1080p (usuario (uso "gaming") (presupuesto "medio") (resolucion "1080p")) => (assert (recomendacion (gpu "RTX 3060 o RX 6600"))))')
        self.expert.build('(defrule gaming-medio-2k (usuario (uso "gaming") (presupuesto "medio") (resolucion "2k")) => (assert (recomendacion (gpu "RTX 3060 Ti o RX 6700 XT"))))')
        self.expert.build('(defrule gaming-medio-4k (usuario (uso "gaming") (presupuesto "medio") (resolucion "4k")) => (assert (recomendacion (gpu "RTX 3070 Ti o RX 6800"))))')
        
        # Presupuesto alto
        self.expert.build('(defrule gaming-alto-1080p (usuario (uso "gaming") (presupuesto "alto") (resolucion "1080p")) => (assert (recomendacion (gpu "RTX 4070 o RX 7800 XT"))))')
        self.expert.build('(defrule gaming-alto-2k (usuario (uso "gaming") (presupuesto "alto") (resolucion "2k")) => (assert (recomendacion (gpu "RTX 4080 o RX 7900 XT"))))')
        self.expert.build('(defrule gaming-alto-4k (usuario (uso "gaming") (presupuesto "alto") (resolucion "4k")) => (assert (recomendacion (gpu "RTX 5090, RTX 4090 o RX 7900 XTX"))))')
        
        # Reglas Edición
        # Presupuesto bajo
        self.expert.build('(defrule edicion-bajo-1080p (usuario (uso "edicion-video") (presupuesto "bajo") (resolucion "1080p")) => (assert (recomendacion (gpu "GTX 1660 Super o ARC A750"))))')
        self.expert.build('(defrule edicion-bajo-2k (usuario (uso "edicion-video") (presupuesto "bajo") (resolucion "2k")) => (assert (recomendacion (gpu "RTX 3050 o RX 6600"))))')
        self.expert.build('(defrule edicion-bajo-4k (usuario (uso "edicion-video") (presupuesto "bajo") (resolucion "4k")) => (assert (recomendacion (gpu "Limitado: RTX 3060 (12GB VRAM)"))))')
        
        # Presupuesto medio
        self.expert.build('(defrule edicion-medio-1080p (usuario (uso "edicion-video") (presupuesto "medio") (resolucion "1080p")) => (assert (recomendacion (gpu "RTX 3060 Ti o RX 6700 XT"))))')
        self.expert.build('(defrule edicion-medio-2k (usuario (uso "edicion-video") (presupuesto "medio") (resolucion "2k")) => (assert (recomendacion (gpu "RTX 3070 o RX 6800"))))')
        self.expert.build('(defrule edicion-medio-4k (usuario (uso "edicion-video") (presupuesto "medio") (resolucion "4k")) => (assert (recomendacion (gpu "RTX 3080 o RX 6800 XT"))))')
        
        # Presupuesto alto
        self.expert.build('(defrule edicion-alto-1080p (usuario (uso "edicion-video") (presupuesto "alto") (resolucion "1080p")) => (assert (recomendacion (gpu "RTX 4070 Ti o RX 7800 XT"))))')
        self.expert.build('(defrule edicion-alto-2k (usuario (uso "edicion-video") (presupuesto "alto") (resolucion "2k")) => (assert (recomendacion (gpu "RTX 4080 o RX 7900 XT"))))')
        self.expert.build('(defrule edicion-alto-4k (usuario (uso "edicion-video") (presupuesto "alto") (resolucion "4k")) => (assert (recomendacion (gpu "RTX 4080 o RTX 4090"))))')
        
        # Reglas IA
        # Presupuesto bajo
        self.expert.build('(defrule ia-bajo (usuario (uso "IA") (presupuesto "bajo")) => (assert (recomendacion (gpu "RTX 3060 o RTX 4060 (12GB VRAM, opción básica IA)"))))')
        
        # Presupuesto medio
        self.expert.build('(defrule ia-medio (usuario (uso "IA") (presupuesto "medio")) => (assert (recomendacion (gpu "RTX 4090 (24 GB VRAM) o RTX 3090 (24GB VRAM)"))))')
        
        # Presupuesto alto
        self.expert.build('(defrule ia-alto (usuario (uso "IA") (presupuesto "alto")) => (assert (recomendacion (gpu "RTX 5090 (32GB VRAM GDDR7, ideal IA avanzada)"))))')
    
    def obtener_recomendacion(self, uso: str, presupuesto: str, resolucion: str = "1080p") -> str:
        """
        Obtiene una recomendación de GPU basada en los parámetros del usuario
        
        Args:
            uso: Tipo de uso (gaming, edicion-video, IA)
            presupuesto: Nivel de presupuesto (bajo, medio, alto)
            resolucion: Resolución deseada (1080p, 2k, 4k) - so lo para gaming y edición
            
        Returns:
            str: Recomendación de GPU
        """
        # Limpiar hechos anteriores
        self.expert.reset()
        
        # Cargar hechos del usuario
        self.expert.assert_string(f'(usuario (uso "{uso}") (presupuesto "{presupuesto}") (resolucion "{resolucion}"))')
        
        # Ejecutar el sistema experto
        self.expert.run()
        
        # Obtener la recomendación
        for fact in self.expert.facts():
            print(fact)
            if fact.template.name == "recomendacion":
                return fact['gpu']
        
        return "No se encontró recomendación para los parámetros especificados"
    
    def obtener_regla_activada(self, uso: str, presupuesto: str, resolucion: str = "1080p") -> str:
        """
        Determina qué regla CLIPS se activó
        
        Args:
            uso: Tipo de uso
            presupuesto: Nivel de presupuesto
            resolucion: Resolución deseada
            
        Returns:
            str: Nombre de la regla activada
        """
        if uso == "gaming":
            return f"gaming-{presupuesto}-{resolucion}"
        elif uso == "edicion-video":
            return f"edicion-{presupuesto}-{resolucion}"
        elif uso == "IA":
            return f"ia-{presupuesto}"
        else:
            return "regla-desconocida"

    def obtener_hechos_activados(self):
        return self.expert.facts()

