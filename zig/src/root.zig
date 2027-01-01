const std = @import("std");

export fn ivhs_kungen_zig_abi_version() callconv(.c) u32 {
    return 1;
}

/// Validates a bounded half-open lesson/catalog range and returns its end.
/// Status: 0 success, 1 null output, 2 invalid or out-of-bounds range.
export fn ivhs_kungen_validate_lesson_span(
    first: u64,
    count: u64,
    total: u64,
    out_end: ?*u64,
) callconv(.c) u8 {
    const destination = out_end orelse return 1;
    if (count == 0 or first > total) return 2;
    if (count > total - first) return 2;
    destination.* = first + count;
    return 0;
}

test "lesson span accepts a valid catalog range" {
    var end: u64 = 0;
    try std.testing.expectEqual(@as(u8, 0), ivhs_kungen_validate_lesson_span(4, 6, 12, &end));
    try std.testing.expectEqual(@as(u64, 10), end);
}

test "lesson span rejects empty and out-of-bounds ranges" {
    var end: u64 = 0;
    try std.testing.expectEqual(@as(u8, 2), ivhs_kungen_validate_lesson_span(0, 0, 10, &end));
    try std.testing.expectEqual(@as(u8, 2), ivhs_kungen_validate_lesson_span(9, 2, 10, &end));
    try std.testing.expectEqual(@as(u8, 1), ivhs_kungen_validate_lesson_span(0, 1, 1, null));
}
