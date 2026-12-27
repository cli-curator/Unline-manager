// WEIF 10003-1(1.1) sandbox core (Zig -> wasm32-freestanding, zero imports)
export fn guard(x: i32, y: i32, w: i32, h: i32, page_w: i32, page_h: i32) i32 {
    const ok = x >= 0 and y >= 0 and w > 0 and h > 0 and x + w <= page_w and y + h <= page_h;
    return if (ok) 1 else 0;
}
