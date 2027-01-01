#ifndef KUNGEN_REAPER_PROVIDER_H
#define KUNGEN_REAPER_PROVIDER_H
#include <stdint.h>
#if defined(_WIN32)
#  if defined(KUNGEN_REAPER_PROVIDER_BUILD)
#    define KUNGEN_REAPER_PROVIDER_API __declspec(dllexport)
#  else
#    define KUNGEN_REAPER_PROVIDER_API __declspec(dllimport)
#  endif
#else
#  define KUNGEN_REAPER_PROVIDER_API __attribute__((visibility("default")))
#endif
#ifdef __cplusplus
extern "C" {
#endif
#define KUNGEN_REAPER_PROVIDER_ABI_VERSION UINT32_C(1)
KUNGEN_REAPER_PROVIDER_API uint32_t kungen_reaper_provider_abi_compatible_v1(uint32_t requested_abi);
KUNGEN_REAPER_PROVIDER_API uint64_t kungen_reaper_context_create_v1(void);
KUNGEN_REAPER_PROVIDER_API int32_t kungen_reaper_module_load_v1(uint64_t context, const char *library_path);
KUNGEN_REAPER_PROVIDER_API int32_t kungen_reaper_call_i64_2_v1(uint64_t context, const char *module_name, const char *function_name, int64_t argument_0, int64_t argument_1);
KUNGEN_REAPER_PROVIDER_API int64_t kungen_reaper_last_i64_v1(uint64_t context);
KUNGEN_REAPER_PROVIDER_API void kungen_reaper_context_destroy_v1(uint64_t context);
#ifdef __cplusplus
}
#endif
#endif
