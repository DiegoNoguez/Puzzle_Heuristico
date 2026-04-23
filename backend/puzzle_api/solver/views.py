import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .heuristica import resolver


@csrf_exempt
def resolver_puzzle(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)

            estado_inicial = data.get("estado_inicial")
            solucion = data.get("solucion")

            if not estado_inicial or not solucion:
                return JsonResponse({"error": "Datos incompletos"}, status=400)

            resultado = resolver(estado_inicial, solucion)

            return JsonResponse({
                "resultado": resultado,
                "pasos": len(resultado)
            })

        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)

    return JsonResponse({"error": "Metodo no permitido"}, status=405)