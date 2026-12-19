import "react-native-url-polyfill/auto";
import { createClient } from "@supabase/supabase-js";
import { env } from "./env";

// Create the client only when a local public key has been configured.
// Session persistence and mobile authentication belong to M3.
export function createSupabaseClient() {
  if (!env.supabasePublishableKey?.startsWith("sb_publishable_")) {
    throw new Error("Configura la clave publicable local de Supabase.");
  }

  return createClient(env.supabaseUrl, env.supabasePublishableKey, {
    auth: {
      persistSession: false,
      autoRefreshToken: false,
      detectSessionInUrl: false,
    },
  });
}
