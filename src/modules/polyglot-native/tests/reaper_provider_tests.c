#include "kungen_reaper_provider.h"
#include "ivhs_polyglot.h"
#include <assert.h>
#include <stdint.h>
int main(int argc, char **argv) {
    uint64_t context;
    assert(argc == 2);
    assert(kungen_reaper_provider_abi_compatible_v1(1U) == 1U);
    assert(kungen_reaper_provider_abi_compatible_v1(2U) == 0U);
    context = kungen_reaper_context_create_v1();
    assert(context != 0U);
    assert(kungen_reaper_module_load_v1(context, argv[1]) == IVHS_STATUS_OK);
    assert(kungen_reaper_call_i64_2_v1(context, "ivhs.example.math", "multiply", 19, 23) == IVHS_STATUS_OK);
    assert(kungen_reaper_last_i64_v1(context) == 437);
    assert(kungen_reaper_call_i64_2_v1(context, "ivhs.example.math", "missing", 1, 2) == IVHS_STATUS_FUNCTION_NOT_FOUND);
    assert(kungen_reaper_last_i64_v1(context) == INT64_MIN);
    kungen_reaper_context_destroy_v1(context);
    return 0;
}
