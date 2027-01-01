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


#include "reaper/provider_sdk_v1.h"

#include <string.h>

static int copy_reaper_text(const ReaperTypedValue *value, char *target, size_t capacity) {
    if (value == NULL || target == NULL || value->kind != REAPER_TYPED_UTF8 ||
        value->as.text.data == NULL || value->as.text.length == 0U ||
        value->as.text.length >= capacity ||
        memchr(value->as.text.data, '\0', value->as.text.length) != NULL)
        return 0;
    memcpy(target, value->as.text.data, value->as.text.length);
    target[value->as.text.length] = '\0';
    return 1;
}

static ReaperTypedStatus kungen_context_create_handler(
    void *context, const ReaperTypedValue *arguments, size_t count, ReaperTypedValue *result
) {
    (void)context; (void)arguments;
    if (count != 0U || result == NULL) return REAPER_TYPED_INVALID_ARGUMENT;
    const uint64_t handle = kungen_reaper_context_create_v1();
    if (handle == 0U) return REAPER_TYPED_HANDLER_ERROR;
    result->kind = REAPER_TYPED_U64; result->flags = 0U; result->as.u64 = handle;
    return REAPER_TYPED_OK;
}

static ReaperTypedStatus kungen_module_load_handler(
    void *context, const ReaperTypedValue *arguments, size_t count, ReaperTypedValue *result
) {
    char path[2048];
    (void)context;
    if (arguments == NULL || result == NULL || count != 2U ||
        arguments[0].kind != REAPER_TYPED_U64 ||
        !copy_reaper_text(&arguments[1], path, sizeof(path)))
        return REAPER_TYPED_INVALID_ARGUMENT;
    result->kind = REAPER_TYPED_I64; result->flags = 0U;
    result->as.i64 = kungen_reaper_module_load_v1(arguments[0].as.u64, path);
    return REAPER_TYPED_OK;
}

static ReaperTypedStatus kungen_call_handler(
    void *context, const ReaperTypedValue *arguments, size_t count, ReaperTypedValue *result
) {
    char module[256], function[256];
    (void)context;
    if (arguments == NULL || result == NULL || count != 5U ||
        arguments[0].kind != REAPER_TYPED_U64 ||
        arguments[3].kind != REAPER_TYPED_I64 ||
        arguments[4].kind != REAPER_TYPED_I64 ||
        !copy_reaper_text(&arguments[1], module, sizeof(module)) ||
        !copy_reaper_text(&arguments[2], function, sizeof(function)))
        return REAPER_TYPED_INVALID_ARGUMENT;
    const int32_t status = kungen_reaper_call_i64_2_v1(
        arguments[0].as.u64, module, function,
        arguments[3].as.i64, arguments[4].as.i64);
    if (status != IVHS_STATUS_OK) return REAPER_TYPED_HANDLER_ERROR;
    result->kind = REAPER_TYPED_I64; result->flags = 0U;
    result->as.i64 = kungen_reaper_last_i64_v1(arguments[0].as.u64);
    return REAPER_TYPED_OK;
}

static ReaperTypedStatus kungen_context_destroy_handler(
    void *context, const ReaperTypedValue *arguments, size_t count, ReaperTypedValue *result
) {
    (void)context;
    if (arguments == NULL || result == NULL || count != 1U ||
        arguments[0].kind != REAPER_TYPED_U64)
        return REAPER_TYPED_INVALID_ARGUMENT;
    kungen_reaper_context_destroy_v1(arguments[0].as.u64);
    result->kind = REAPER_TYPED_I64; result->flags = 0U; result->as.i64 = 0;
    return REAPER_TYPED_OK;
}

static int32_t kungen_register_one(
    const ReaperProviderHostV1 *host,
    const char *suffix,
    const char *domain,
    const char *name,
    const ReaperTypedOperationSpec *operation
) {
    const ReaperProviderExportV1 provider_export = {
        (uint32_t)sizeof(ReaperProviderExportV1), suffix, domain, name,
        1U, 0U, 0U, operation
    };
    return host->register_export(host->context, &provider_export);
}

int32_t reaper_provider_register_v1(const ReaperProviderHostV1 *host) {
    static const ReaperTypedArgumentSpec load_args[] = {
        {.kind = REAPER_TYPED_U64}, {.kind = REAPER_TYPED_UTF8, .max_length = 2047U}
    };
    static const ReaperTypedArgumentSpec call_args[] = {
        {.kind = REAPER_TYPED_U64},
        {.kind = REAPER_TYPED_UTF8, .max_length = 255U},
        {.kind = REAPER_TYPED_UTF8, .max_length = 255U},
        {.kind = REAPER_TYPED_I64}, {.kind = REAPER_TYPED_I64}
    };
    static const ReaperTypedArgumentSpec destroy_args[] = {{.kind = REAPER_TYPED_U64}};
    static const ReaperTypedOperationSpec create_op = {
        "polyglot", "context_create", 1U, 0U, 0U, NULL, 0U,
        {.kind = REAPER_TYPED_U64}, kungen_context_create_handler, NULL
    };
    static const ReaperTypedOperationSpec load_op = {
        "polyglot", "module_load", 1U, 0U, 0U, load_args, 2U,
        {.kind = REAPER_TYPED_I64}, kungen_module_load_handler, NULL
    };
    static const ReaperTypedOperationSpec call_op = {
        "polyglot", "call_i64_2", 1U, 0U, 0U, call_args, 5U,
        {.kind = REAPER_TYPED_I64}, kungen_call_handler, NULL
    };
    static const ReaperTypedOperationSpec destroy_op = {
        "polyglot", "context_destroy", 1U, 0U, 0U, destroy_args, 1U,
        {.kind = REAPER_TYPED_I64}, kungen_context_destroy_handler, NULL
    };
    if (host == NULL || host->struct_size < (uint32_t)sizeof(*host) ||
        host->abi_version != REAPER_PROVIDER_SDK_ABI_VERSION ||
        host->identity == NULL || host->register_export == NULL)
        return REAPER_PROVIDER_SDK_ABI_MISMATCH;

    if (kungen_register_one(host, "polyglot.context_create", "polyglot", "context_create", &create_op) != REAPER_PROVIDER_SDK_OK)
        return REAPER_PROVIDER_SDK_REGISTRATION_FAILED;
    if (kungen_register_one(host, "polyglot.module_load", "polyglot", "module_load", &load_op) != REAPER_PROVIDER_SDK_OK)
        return REAPER_PROVIDER_SDK_REGISTRATION_FAILED;
    if (kungen_register_one(host, "polyglot.call_i64_2", "polyglot", "call_i64_2", &call_op) != REAPER_PROVIDER_SDK_OK)
        return REAPER_PROVIDER_SDK_REGISTRATION_FAILED;
    if (kungen_register_one(host, "polyglot.context_destroy", "polyglot", "context_destroy", &destroy_op) != REAPER_PROVIDER_SDK_OK)
        return REAPER_PROVIDER_SDK_REGISTRATION_FAILED;
    return REAPER_PROVIDER_SDK_OK;
}
