← [上一页: 3.5 IO实际值转换及Type定义说明](../device-specifications/3.5-IO实际值转换及Type定义说明) | [下一页: // 返回 25.0](DeviceSpec-返回-25.0)

---

# 异常数据返回-1   
def get_io_friend_val(io_type, io_val):
    if not isinstance(io_type, int) or not isinstance(io_val, int):
        return -1
    if io_type == 0x1E:
        return -1
    if io_type & 0x7e == 0x2:
        return struct.unpack('!f', struct.pack('!i', io_val))[0]
    else:
        precision = 1
        if io_type & 0x78 == 0x08:
            precision = (io_type & 0x06) / 2 + 1
            precision = math.pow(10, precision)
        if io_val > 0x7fff:
            io_val = io_val - 0x10000
        return io_val / precision

    # IO.v = get_io_friend_val(136, 250)   

---

← [上一页: 3.5 IO实际值转换及Type定义说明](../device-specifications/3.5-IO实际值转换及Type定义说明) | [下一页: // 返回 25.0](DeviceSpec-返回-25.0)

[📋 返回目录](Home)