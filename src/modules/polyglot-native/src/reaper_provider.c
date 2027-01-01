#include "kungen_reaper_provider.h"
#include "ivhs_polyglot.h"
#include <stdint.h>
#include <stdlib.h>

typedef struct { ivhs_context *runtime; int64_t last_result; int32_t last_status; } KungenReaperContext;

static KungenReaperContext *context_from_handle(uint64_t handle) {
    if (handle == 0U || handle > (uint64_t)UINTPTR_MAX) return NULL;
    return (KungenReaperContext *)(uintptr_t)handle;
}

uint32_t kungen_reaper_provider_abi_compatible_v1(uint32_t requested_abi) {
    return requested_abi == KUNGEN_REAPER_PROVIDER_ABI_VERSION &&
        IVHS_POLYGLOT_ABI_VERSION == 1u ? UINT32_C(1) : UINT32_C(0);
}

uint64_t kungen_reaper_context_create_v1(void) {
    ivhs_error error;
    KungenReaperContext *context = (KungenReaperContext *)calloc(1U, sizeof(*context));
    if (context == NULL) return 0U;
    context->runtime = ivhs_context_create(&error);
    if (context->runtime == NULL) { free(context); return 0U; }
    context->last_status = IVHS_STATUS_OK;
    return (uint64_t)(uintptr_t)context;
}

int32_t kungen_reaper_module_load_v1(uint64_t handle, const char *library_path) {
    KungenReaperContext *context = context_from_handle(handle);
    ivhs_error error;
    ivhs_status status;
    if (context == NULL || context->runtime == NULL || library_path == NULL || library_path[0] == '\0')
        return IVHS_STATUS_INVALID_ARGUMENT;
    status = ivhs_load_module(context->runtime, library_path, &error);
    context->last_status = status;
    return status;
}

int32_t kungen_reaper_call_i64_2_v1(
    uint64_t handle, const char *module_name, const char *function_name,
    int64_t argument_0, int64_t argument_1
) {
    KungenReaperContext *context = context_from_handle(handle);
    ivhs_value arguments[2] = {{0}};
    ivhs_value result = {0};
    ivhs_error error;
    ivhs_status status;
    if (context == NULL || context->runtime == NULL || module_name == NULL || function_name == NULL)
        return IVHS_STATUS_INVALID_ARGUMENT;
    arguments[0].kind = IVHS_VALUE_I64; arguments[0].as.i64 = argument_0;
    arguments[1].kind = IVHS_VALUE_I64; arguments[1].as.i64 = argument_1;
    status = ivhs_call(context->runtime, module_name, function_name, arguments, 2U, &result, &error);
    context->last_status = status;
    if (status == IVHS_STATUS_OK && result.kind == IVHS_VALUE_I64 && result.flags == 0U)
        context->last_result = result.as.i64;
    else if (status == IVHS_STATUS_OK)
        context->last_status = IVHS_STATUS_MODULE_FAILURE;
    return context->last_status;
}

int64_t kungen_reaper_last_i64_v1(uint64_t handle) {
    KungenReaperContext *context = context_from_handle(handle);
    if (context == NULL || context->runtime == NULL || context->last_status != IVHS_STATUS_OK)
        return INT64_MIN;
    return context->last_result;
}

void kungen_reaper_context_destroy_v1(uint64_t handle) {
    KungenReaperContext *context = context_from_handle(handle);
    if (context == NULL) return;
    ivhs_context_destroy(context->runtime);
    context->runtime = NULL;
    free(context);
}
