from supabase import create_client

url = "PEGA_AQUI_TU_URL"
key = "PEGA_AQUI_TU_API_KEY"

supabase = create_client(url, key)

print("AI scanner conectado correctamente")
