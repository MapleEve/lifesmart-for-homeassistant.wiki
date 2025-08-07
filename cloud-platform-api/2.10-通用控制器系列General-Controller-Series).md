← [上一页: 表2-19-1](CloudAPI-表2-19-1) | [下一页: Note:](DeviceSpec-重要说明)

---

### 2.10 通用控制器系列（General Controller Series)

#### 2.10.1 通用控制器（General Controller)

| Devtype/cls | IO idx | IO名称    | 属性值描述                             | RW | 下发命令描述 |
|-------------|--------|---------|-----------------------------------|----|--------|
| SL_P        | P1     | 控制参数    | 详见如下：Note                         | RW |        |
| SL_P        | P2     | Ctrl1   | type&1==1表示打开；<br/>type&1==0表示关闭; | RW |        |
| SL_P        | P3     | Ctrl2   | type&1==1表示打开；<br/>type&1==0表示关闭； | RW |        |
| SL_P        | P4     | Ctrl3   | type&1==1表示打开;                    | RW |        |
| SL_P        | P5     | Status1 | type&1==1表示有状态触发，仅自由模式有效          | R  |        |
| SL_P        | P6     | Status2 | type&1==1表示有状态触发，仅自由模式有效          | R  |        |
| SL_P        | P7     | Status3 | type&1==1表示有状态触发，仅自由模式有效          | R  |        |


---

← [上一页: 表2-19-1](CloudAPI-表2-19-1) | [下一页: Note:](DeviceSpec-重要说明)

[📋 返回目录](Home)