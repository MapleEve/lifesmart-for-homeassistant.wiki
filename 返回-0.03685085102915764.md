← [上一页: 3.4 IO值浮点类型说明](CloudAPI-3.4-IO值浮点类型说明) | [下一页: 3.5 IO实际值转换及Type定义说明](3.5-IO实际值转换及Type定义说明)

---

# 返回 0.03685085102915764
```

##### JavaScript代码示例：

```javascript
var ieee32ToFloat = function (intval) {
    var fval = 0.0;
    var x;//exponent
    var m;//mantissa
    var s;//sign
    s = (intval & 0x80000000) ? -1 : 1;
    x = ((intval >> 23) & 0xFF);
    m = (intval & 0x7FFFFF);
    switch (x) {
        case 0:
            //zero, do nothing, ignore negative zero and subnormals
            break;
        case 0xFF:
            if (m) fval = NaN;
            else if (s > 0) fval = Number.POSITIVE_INFINITY;
            else fval = Number.NEGATIVE_INFINITY;
            break;
        default:
            x -= 127;
            m += 0x800000;
            fval = s * (m / 8388608.0) * Math.pow(2, x);
            break;
    }
    return fval;
}

var realVal = ieee32ToFloat(1024913643)
```

### 3.5 IO实际值转换及Type定义说明

IoT应用中常见的IO数据有很多种类，描述设备状态的数据如：

- 开关的状态：1个bit位即可表示
- 温湿度：1位小数位的浮点数字
- 彩灯颜色：RGB/RGBW(4字节)
- 一副图像：长度可达上百κ字节
- 一段声音：长度可达上百κ字节

描述设备规格的数据：

- 输入/输出：用来表示数据流向
- 模拟量精度：用来描述AD采样精度(1-32bit的数值)

为了统一的协议层处理，我们定义一种统一的标准来描述这些数据，常用的做法是采用TLV格式(type+length+value)
。考虑到射频和串口协议的带宽资源及其有限，MCU的RAM资源也十分紧张，TLV数据在系统数据库中保存和分析的开销也会很重。在CoSS系统中我们设计了一套巧妙的数据表示方式，对于各种形式的IoT数据，采用此方式统一描述，同时有以下优点：

- 表示数据的同时还能描述数据的精度/方向
- 同时包含模拟量和开关量信息(例如灯的开关状态和当前的亮度，开关和亮度信息不冲突)
- 对于非大数据块的数据，上层可以用单一列的数值(int64/double)来进行存储和分析

CoSS系统中对于数据，用TYPE+VAL的方式进行表示，TYPE是一个8位(1个字节)的数字，用来表示数据的类型，VAL是额外的数据信息，VAL的长度由TYPE的值决定。

![](images/a39ee6411adae788db2ece0199b14a7d386d55b8962186ba0232019a89a35ec8.jpg)

TYPE定义

| bit位   | 说明           | 备注                  |
|--------|--------------|---------------------|
| bit7   | 表示数据流向，输入/输出 | 1：输出，0：输入 如开关状态为输入， |
| bit6-1 | 描述数据类型/精度    |                     |
| bit0   | 表示开关状态       | 1：打开，0：关闭           |

##### TYPE（bit6-1）定义描述

| bit6-bit1值 | VAL长度 (byte) | 用途                                                                                                                  |
|------------|--------------|---------------------------------------------------------------------------------------------------------------------|
| 001xxx     | 待定(XXX不能都为1) | -                                                                                                                   |
| 001111     | 0            | 无效数据，用来表示异常                                                                                                         |
| 000000     | 0            | 开关量数据，只需要type的bit0来表示开关状态                                                                                           |
| 1xxxxx     | 1-4          | 模拟量数据，xxxxx表示精度，实际精度=xxxxx+1个数目的bit位数，通常用来表示1-32位的二进制数； 如：二进制xxxxx为11111时，实际精度为31+1=32，所以xxxxx为11111时，实际精度为32位二进制数。 |
| 0001xx     | 2            | 16位整形表示的浮点数，xx是10进制的小数位， xx=0时，精度为1个小数位，.0； xx=1时，精度为2个小数位，.00； xx=2时，精度为3个小数位，.000； xx=3时，精度为4个小数位，.0000；          |
| 000001     | 4            | Float32                                                                                                             |

#### 3.5.1 如何判断IO实际值是否需要手动转换?

假设某个IO数据为 IO：{ type：IO_TYPE，val：IO_VAL，v:REAL_VAL？}
一般而言使用接口获取当前IO数据时，后台会自动进行IO实际值的转换，接口返回的IO字段键为"v"
，若接口调用获取IO详情中没有包含该字段信息时，UI需要显示该IO的实际值（友好值）时，则需要通过IO_TYPE和IO_VAL进行转换。

某个获取设备信息的API请求回应中关于IO信息片段如下：

```json
"cls": "V_485_P",
"data": {
"H2SPPM": {"type": 10, "v": 0.05, "val": 5, "valts": 1656492389816},
"PM": {"type": 94, "v": 26, "val": 26, "valts": 1656492389816},
"TVOC": {"type": 10, "v": 0.23, "val": 23, "valts": 1656492389816}
},
"name": "环境",
"stat": 1,
```

如上，其中IO
TVOC的v后台进行了自动转换则不需要手动进行转换。只有IO数据中IO.v的值不存在时需要进行转换，我们假设转换的函数名字为"
getIoFriendVal"

```javascript
IO: {
    type:IO_TYPE, val
:
    IO_VAL, v
:
    REAL_VAL
} // IO数据存在实际值IO.v字段信息，不需要手动转换
IO: {
    type:IO_TYPE, val
:
    IO_VAL
} // IO数据不存在实际值IO.v，需要手动调用转换函数，使得 IO.v = getIoFriendVal(IO_TYPE, IO_VAL)
```

建议在需要使用IO实际值的地方进行类似如下的取值：

```javascript
if (not IO.v
)
then
// getIoFriendVal 在转换时可以存在异常数据，需要进行有效性判定，具体以getIoFriendVal的非法返回值来进行判定，这里只是伪代码示例
IO.v = getIoFriendVal(IO_TYPE, IO_VAL)
if (not IO.v
)
then
IO.v = IO_VAL
end
end
```

#### 3.5.2 如何转换IO的实际值

假设 IO：{ type:136，val:250 }
如下示例代码，其中已经包含IO值浮点类型的判定和转换：

##### Java代码示例：

```java
// 获取该IO值的精度，用于val与friendVal的相互转换
// 常规的有：10，100，1000，10000。
public static int getIovalPrecision(int ioType) {
    if ((ioType & 0x78) == 0x08) {
        int precision = (ioType & 0x06) / 2;
        if (precision == 0) return 10;
        else if (precision == 1) return 100;
        else if (precision == 2) return 1000;
        else if (precision == 3) return 10000;
    }
    return 1;
}

// 异常数据返回null
public static Double getIoFriendVal(int ioType, int ioVal) {
    if (ioType == 0x1E) return null;
    if ((ioType & 0x7e) == 0x2) {
        return Float.intBitsToFloat(ioVal);
    }
    int precision = getIovalPrecision(ioType);
    return (ioVal > 0x7fff ? (ioVal - 0x10000) : ioVal) / (double)precision;
}

// IO.v = getIoFriendVal(136, 250) // 返回 25.00
```

##### Python代码示例：

```python

---

← [上一页: 3.4 IO值浮点类型说明](CloudAPI-3.4-IO值浮点类型说明) | [下一页: 3.5 IO实际值转换及Type定义说明](3.5-IO实际值转换及Type定义说明)

[📋 返回目录](Home)