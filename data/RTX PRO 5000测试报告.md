# RTX PRO 5000测试报告

# 测试结论

*   基础性能
    
    *   算力
        
        *   实测Sustain Gemm性能，RTX PRO 5000-72G比RTX PRO 5000-48G高4.6%，RTX PRO 5000-48G是L20的2.09倍，是RTX5090-32G的78.9%，是RTX PRO 6000-96G的63.6%。
            
    *   显存
        
        *   HBM实测最大带宽对比，RTX PRO 5000-72G比RTX PRO 5000-48G性能一致，RTX PRO 5000-48G是L20的1.61倍，是RTX5090-32G的72.9%。
            
    *   PCIe&P2P带宽
        
        *   H2D和D2H带宽达到56.6GB/s，符合PCIe5.0的标准。
            
        *   P2P带宽，在同一个Socket下双向P2P带宽是102GB/s，跨Socket时双向P2P带宽达到93GB/s。符合预期。
            

*   模型性能
    
    *   文本生成模型（Qwen3-8B、Qwen3-30、Qwen3-32B）
        
        *   RTX PRO 5000-72G比RTX PRO 5000-48G高13.5%，RTX PRO 5000-48G的性能是L20的1.83倍，是RTX5090-32G的90%，是RTX PRO 6000-96G的69.8%
            
    *   文生视频模型（Wan2.2-T2V-A14B）
        
        *   RTX PRO 5000-72G比RTX PRO 5000-48G高10.3%，RTX PRO 5000-48G的性能是RTX5090-32G的85.4%，是RTX PRO 6000-96G的61.7%。
            
    *   文生图模型（SD-XL）
        
        *   RTX PRO 5000-72G比RTX PRO 5000-48G高4%，RTX PRO 5000-48G的性能是L20的1.47倍，是RTX5090-32G的79.0%，是RTX PRO 6000-96G的64.8%。
            
    *   多模态模型（Qwen2.5-VL-72B）
        
        *   RTX PRO 5000-72G比RTX PRO 5000-48G高36%，RTX PRO 5000-48G的性能是RTX5090-32G的63.3%，是RTX PRO 6000-96G的46.1%。
            
    *   集团搜推广场景
        
        *   主搜CTR三个模型中，RTX PRO 5000-48G相比于l20性能提升明显20%～60%，基于transformer模型的主搜CTR hiformer模型性能提升最高有60%，但首猜CTR模型在PRO 5000下性能提升较低只有10%左右。
            
        *   广告各模型在RTX PRO 5000-48G上相对于l20的性能提升整体差异不大在10%～20%之间。
            
        *   RTX PRO 5000-72G与RTX PRO 5000-48G相比，大部分模型打不到功耗上限，显存使用不超过32G，两个卡上性能差异不大，但个别模型（例如广告展示召回）可以打到功耗上限，在PRO5000-72G卡型上相比PRO5000-48G卡型性能提高约6%。
            

# 服务器团队测试

## 测试环境

#### 测试机配置：

|  | 详细配置 |
| --- | --- |
| CPU | AMD EPYC 9A75 64-Core Processor \* 2 |
| 内存 | 96GB \* 24 |
| 硬盘 | 480GB SataSSD |
| 网卡 | NA |
| GPU | RTX PRO 5000-48G / RTX PRO 5000-72G \* 8 |
| PCIe拓扑 | 八上行 |

#### 系统拓扑：

![image](https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/a/pgZGPA9qvUbmXoql/2937025bf28743309c0a1a3855bf2a370521.png)

## 测试数据

### 基础性能测试

Spec对比

| 属性 | L20N 48G | L20N 72G | RTX 5880 ada | L20 | RTX5090-32GB | RTX PRO 6000 |
| --- | --- | --- | --- | --- | --- | --- |
| 架构名称 | Blackwell | Blackwell | Ada Lovelace | Ada Lovelace | Blackwell | Blackwell |
| 显存大小(GB) | 48 | 72 | 48 | 48 | 32 | 96 |
| 显存类型 | GDDR7 | GDDR7 | GDDR6 | GDDR6 | GDDR7 | GDDR7 |
| 显存位宽(bit) | 384 | 384 | 384 | 384 | 512 | 512 |
| 显存带宽(GB/s) | 1344 | 1344 | 960 | 864 | 1792 | 1597 |
| 外接总线类型 | PCIe5.0x16 | PCIe5.0x16 | PCIe4.0x16 | PCIe4.0x16 | PCIe5.0x16 | PCIe5.0x16 |
| TDP(W) | 300 | 350 | 285 | 350 | 575 | 600 |
| FP32(TFLOPS) | 68.6 | 68.6 | 69 | 59.8 | 104.8 | 117 |
| FP16\_Tensor(TFLOPS) | 274 | 274 | 277 | 119.5 | 419 | 468 |
| FP8\_Tensor(TFLOPS) | 536 | 536 | 554 | 239 | 838 | 936 |
| FP4\_Tensor(TFLOPS) | 1071 | 1071 | 不支持 | 不支持 | 1676 | 1872 |

#### 算力测试

Peak GEMM测试

| Peak GEMM <br>（TFLOPS） | RTX PRO 5000 - 48G (TFlops) | RTX PRO 5000 - 72G (TFlops) |
| --- | --- | --- |
| FP32 | 54.8 | 54.4 |
| TF32 | 124.6 | 123.7 |
| FP8 | 498.1 | 494.0 |
| FP16 | 243.1 | 247.4 |
| FP4 | 994.7 | 986.8 |

Sustain GEMM测试

[请至钉钉文档查看「电子表格」](https://alidocs.dingtalk.com/i/nodes/qnYMoO1rWxrkmoj2I0w5vgj9J47Z3je9?corpId=dingd8e1123006514592&editNotify=true&iframeQuery=anchorId%3DX02mjfn90i7f3uf541yced&utm_medium=im_card&utm_scene=person_space&utm_source=im)

#### 显存带宽测试

[请至钉钉文档查看「电子表格」](https://alidocs.dingtalk.com/i/nodes/qnYMoO1rWxrkmoj2I0w5vgj9J47Z3je9?corpId=dingd8e1123006514592&editNotify=true&iframeQuery=anchorId%3DX02mjfng00zmgphrbxmyt&utm_medium=im_card&utm_scene=person_space&utm_source=im)

#### PCIe带宽测试

| PCIE Bandwidth | RTX PRO 5000 - 48G | RTX PRO 5000 - 72G | L20-48G-350W | 5090-32G-575W | RTX-Pro-6000D-600W | RTX-Pro-6000-600W |
| --- | --- | --- | --- | --- | --- | --- |
| Host to Device Bandwidth（GB/s) | 56.9 | 56.9 | 25.2 | 56.2 | 57.4 | 55.5 |
| Device to Host Bandwidth（GB/s) | 56.6 | 56.5 | 26.2 | 50.9 | 56.3 | 57.3 |

[请至钉钉文档查看附件《gpu\_pciebandwidth\_test\_unit\_2025\_1210\_143701.log》](https://alidocs.dingtalk.com/i/nodes/qnYMoO1rWxrkmoj2I0w5vgj9J47Z3je9?corpId=dingd8e1123006514592&editNotify=true&iframeQuery=anchorId%3DX02mjfn44yey0v6vfj86r8&utm_medium=im_card&utm_scene=person_space&utm_source=im)

#### P2P测试

|  | 同Socket（GB/s） | 跨Socket（GB/s） |
| --- | --- | --- |
| RTX PRO 5000-48G | 单向：53<br>双向：102 | 单向：48<br>双向：93 |
| RTX PRO 5000-72G | 单向：53<br>双向：102 | 单向：48<br>双向：93 |

```shell
[root@localhost p2pBandwidthLatencyTest]# ./p2pBandwidthLatencyTest
[P2P (Peer-to-Peer) GPU Bandwidth Latency Test]
Device: 0, NVIDIA RTX PRO 5000 Blackwell, pciBusID: 3, pciDeviceID: 0, pciDomainID:0
Device: 1, NVIDIA RTX PRO 5000 Blackwell, pciBusID: 64, pciDeviceID: 0, pciDomainID:0
Device: 2, NVIDIA RTX PRO 5000 Blackwell, pciBusID: c3, pciDeviceID: 0, pciDomainID:0
Device: 3, NVIDIA RTX PRO 5000 Blackwell, pciBusID: e3, pciDeviceID: 0, pciDomainID:0
Device: 4, NVIDIA RTX PRO 5000 Blackwell, pciBusID: 4, pciDeviceID: 0, pciDomainID:1
Device: 5, NVIDIA RTX PRO 5000 Blackwell, pciBusID: 23, pciDeviceID: 0, pciDomainID:1
Device: 6, NVIDIA RTX PRO 5000 Blackwell, pciBusID: 84, pciDeviceID: 0, pciDomainID:1
Device: 7, NVIDIA RTX PRO 5000 Blackwell, pciBusID: e4, pciDeviceID: 0, pciDomainID:1
Device=0 CAN Access Peer Device=1
Device=0 CAN Access Peer Device=2
Device=0 CAN Access Peer Device=3
Device=0 CAN Access Peer Device=4
Device=0 CAN Access Peer Device=5
Device=0 CAN Access Peer Device=6
Device=0 CAN Access Peer Device=7
Device=1 CAN Access Peer Device=0
Device=1 CAN Access Peer Device=2
Device=1 CAN Access Peer Device=3
Device=1 CAN Access Peer Device=4
Device=1 CAN Access Peer Device=5
Device=1 CAN Access Peer Device=6
Device=1 CAN Access Peer Device=7
Device=2 CAN Access Peer Device=0
Device=2 CAN Access Peer Device=1
Device=2 CAN Access Peer Device=3
Device=2 CAN Access Peer Device=4
Device=2 CAN Access Peer Device=5
Device=2 CAN Access Peer Device=6
Device=2 CAN Access Peer Device=7
Device=3 CAN Access Peer Device=0
Device=3 CAN Access Peer Device=1
Device=3 CAN Access Peer Device=2
Device=3 CAN Access Peer Device=4
Device=3 CAN Access Peer Device=5
Device=3 CAN Access Peer Device=6
Device=3 CAN Access Peer Device=7
Device=4 CAN Access Peer Device=0
Device=4 CAN Access Peer Device=1
Device=4 CAN Access Peer Device=2
Device=4 CAN Access Peer Device=3
Device=4 CAN Access Peer Device=5
Device=4 CAN Access Peer Device=6
Device=4 CAN Access Peer Device=7
Device=5 CAN Access Peer Device=0
Device=5 CAN Access Peer Device=1
Device=5 CAN Access Peer Device=2
Device=5 CAN Access Peer Device=3
Device=5 CAN Access Peer Device=4
Device=5 CAN Access Peer Device=6
Device=5 CAN Access Peer Device=7
Device=6 CAN Access Peer Device=0
Device=6 CAN Access Peer Device=1
Device=6 CAN Access Peer Device=2
Device=6 CAN Access Peer Device=3
Device=6 CAN Access Peer Device=4
Device=6 CAN Access Peer Device=5
Device=6 CAN Access Peer Device=7
Device=7 CAN Access Peer Device=0
Device=7 CAN Access Peer Device=1
Device=7 CAN Access Peer Device=2
Device=7 CAN Access Peer Device=3
Device=7 CAN Access Peer Device=4
Device=7 CAN Access Peer Device=5
Device=7 CAN Access Peer Device=6

***NOTE: In case a device doesn't have P2P access to other one, it falls back to normal memcopy procedure.
So you can see lesser Bandwidth (GB/s) and unstable Latency (us) in those cases.

P2P Connectivity Matrix
     D\D     0     1     2     3     4     5     6     7
     0	     1     1     1     1     1     1     1     1
     1	     1     1     1     1     1     1     1     1
     2	     1     1     1     1     1     1     1     1
     3	     1     1     1     1     1     1     1     1
     4	     1     1     1     1     1     1     1     1
     5	     1     1     1     1     1     1     1     1
     6	     1     1     1     1     1     1     1     1
     7	     1     1     1     1     1     1     1     1
Unidirectional P2P=Disabled Bandwidth Matrix (GB/s)
   D\D     0      1      2      3      4      5      6      7
     0 1111.31  41.24  41.34  41.41  40.95  40.74  40.88  40.70
     1  41.37 1133.92  41.32  41.37  40.99  40.68  40.84  40.70
     2  41.38  41.23 1128.95  41.50  40.99  40.64  40.91  40.68
     3  41.38  41.28  41.38 1132.27  41.06  40.75  40.92  40.89
     4  41.03  41.24  41.22  41.46 1137.22  40.26  40.61  40.46
     5  41.42  41.25  41.36  41.26  40.76 1132.27  40.73  40.37
     6  41.01  41.24  41.33  41.09  40.73  40.42 1133.92  40.49
     7  41.08  41.29  41.26  41.13  40.77  40.31  40.68 1133.92
Unidirectional P2P=Enabled Bandwidth (P2P Writes) Matrix (GB/s)
   D\D     0      1      2      3      4      5      6      7
     0 1108.18  53.20  53.22  53.00  47.91  47.62  48.49  47.89
     1  52.90 1127.34  52.60  52.82  48.42  48.10  47.72  47.89
     2  52.77  53.16 1128.97  53.27  48.05  48.41  48.22  48.89
     3  53.06  52.86  53.34 1127.34  48.78  47.60  48.13  49.14
     4  48.40  48.13  48.43  47.84 1128.97  52.74  52.76  52.75
     5  48.77  48.08  49.07  48.52  52.77 1128.97  52.79  52.56
     6  48.39  48.01  49.20  48.17  52.50  53.00 1132.25  52.85
     7  48.61  49.27  48.44  48.66  52.66  53.31  53.01 1130.58
Bidirectional P2P=Disabled Bandwidth Matrix (GB/s)
   D\D     0      1      2      3      4      5      6      7
     0 1114.44  51.30  51.38  51.58  51.33  50.85  51.03  50.98
     1  51.67 1120.84  51.73  51.06  51.21  50.11  51.36  50.38
     2  51.95  51.44 1120.44  51.20  51.27  51.01  50.86  51.16
     3  51.08  50.99  50.30 1120.44  51.28  50.47  50.47  50.61
     4  51.35  51.52  51.56  51.51 1118.43  50.40  51.94  51.11
     5  50.06  50.01  50.32  50.18  50.83 1122.45  50.31  49.66
     6  51.17  51.56  51.21  50.94  51.14  50.66 1122.46  48.58
     7  50.74  50.27  50.64  50.40  51.20  49.74  48.90 1122.46
Bidirectional P2P=Enabled Bandwidth Matrix (GB/s)
   D\D     0      1      2      3      4      5      6      7
     0 1109.72 102.93 102.89 102.90  93.66  93.37  93.52  94.78
     1 103.08 1124.87 102.79 102.84  94.56  93.77  94.24  94.50
     2 102.80 102.83 1119.23 102.91  93.71  94.74  94.27  94.74
     3 102.87 102.88 102.84 1117.23  94.73  93.53  94.21  94.26
     4  93.58  94.39  94.48  94.67 1122.45 102.92 102.69 102.26
     5  93.56  93.59  93.63  94.51 102.91 1121.24 102.37 102.83
     6  94.27  94.39  94.67  93.48 102.80 102.85 1117.23 102.96
     7  93.67  94.42  94.53  94.59 102.36 102.26 102.43 1116.83
P2P=Disabled Latency Matrix (us)
   GPU     0      1      2      3      4      5      6      7
     0   2.07  14.63  14.75  14.84  16.11  16.25  15.72  15.93
     1  14.60   2.07  14.62  14.72  16.20  16.20  15.71  16.02
     2  14.61  14.63   2.07  14.54  16.14  16.20  16.03  16.20
     3  14.59  14.54  14.56   2.07  16.19  16.22  15.70  16.01
     4  15.43  15.39  15.46  15.48   2.07  16.25  15.99  16.21
     5  15.46  15.59  15.49  15.51  16.21   2.07  16.08  16.28
     6  15.43  15.46  15.46  15.45  16.07  16.27   2.07  15.91
     7  15.43  15.39  15.39  15.39  16.25  16.25  16.11   2.07

   CPU     0      1      2      3      4      5      6      7
     0   1.81   5.04   5.09   4.75   5.46   5.82   5.62   5.37
     1   4.92   1.84   5.15   4.85   5.55   5.91   5.67   5.52
     2   4.96   5.02   1.86   4.94   5.64   5.96   5.78   5.62
     3   4.69   4.80   4.91   1.76   5.43   5.75   5.60   5.34
     4   5.18   5.26   5.46   5.16   2.01   6.27   6.02   5.86
     5   5.44   5.54   5.70   5.38   6.09   2.13   6.30   6.08
     6   5.25   5.39   5.56   5.27   6.00   6.36   2.06   5.94
     7   5.20   5.31   5.45   5.13   5.89   6.35   6.05   2.00
P2P=Enabled Latency (P2P Writes) Matrix (us)
   GPU     0      1      2      3      4      5      6      7
     0   2.07   0.39   0.37   0.45   0.38   0.46   0.45   0.38
     1   0.37   2.07   0.37   0.38   0.38   0.39   0.45   0.37
     2   0.45   0.38   2.07   0.38   0.45   0.40   0.39   0.39
     3   0.38   0.37   0.38   2.07   0.46   0.39   0.38   0.38
     4   0.42   0.40   0.40   0.42   2.07   0.40   0.40   0.39
     5   0.41   0.40   0.40   0.41   0.41   2.07   0.47   0.39
     6   0.40   0.40   0.47   0.40   0.47   0.46   2.07   0.46
     7   0.47   0.41   0.41   0.40   0.46   0.40   0.45   2.07

   CPU     0      1      2      3      4      5      6      7
     0   1.84   1.26   1.26   1.26   1.24   1.25   1.25   1.26
     1   1.34   1.85   1.32   1.32   1.36   1.43   1.30   1.31
     2   1.48   1.36   1.93   1.41   1.35   1.36   1.34   1.34
     3   1.31   1.25   1.25   1.81   1.24   1.25   1.23   1.24
     4   1.64   1.52   1.53   1.53   2.09   1.51   1.49   1.49
     5   1.71   1.63   1.63   1.63   1.63   2.17   1.65   1.62
     6   1.63   1.55   1.55   1.55   1.55   1.54   2.07   1.53
     7   1.57   1.50   1.52   1.51   1.49   1.51   1.49   2.10

NOTE: The CUDA Samples are not meant for performance measurements. Results may vary when GPU Boost is enabled.
```
```shell
[root@localhost p2pBandwidthLatencyTest]# ./p2pBandwidthLatencyTest
[P2P (Peer-to-Peer) GPU Bandwidth Latency Test]
Device: 0, NVIDIA Graphics Device, pciBusID: 3, pciDeviceID: 0, pciDomainID:0
Device: 1, NVIDIA Graphics Device, pciBusID: 64, pciDeviceID: 0, pciDomainID:0
Device: 2, NVIDIA Graphics Device, pciBusID: c3, pciDeviceID: 0, pciDomainID:0
Device: 3, NVIDIA Graphics Device, pciBusID: e3, pciDeviceID: 0, pciDomainID:0
Device: 4, NVIDIA Graphics Device, pciBusID: 4, pciDeviceID: 0, pciDomainID:1
Device: 5, NVIDIA Graphics Device, pciBusID: 23, pciDeviceID: 0, pciDomainID:1
Device: 6, NVIDIA Graphics Device, pciBusID: 84, pciDeviceID: 0, pciDomainID:1
Device: 7, NVIDIA Graphics Device, pciBusID: e4, pciDeviceID: 0, pciDomainID:1
Device=0 CAN Access Peer Device=1
Device=0 CAN Access Peer Device=2
Device=0 CAN Access Peer Device=3
Device=0 CAN Access Peer Device=4
Device=0 CAN Access Peer Device=5
Device=0 CAN Access Peer Device=6
Device=0 CAN Access Peer Device=7
Device=1 CAN Access Peer Device=0
Device=1 CAN Access Peer Device=2
Device=1 CAN Access Peer Device=3
Device=1 CAN Access Peer Device=4
Device=1 CAN Access Peer Device=5
Device=1 CAN Access Peer Device=6
Device=1 CAN Access Peer Device=7
Device=2 CAN Access Peer Device=0
Device=2 CAN Access Peer Device=1
Device=2 CAN Access Peer Device=3
Device=2 CAN Access Peer Device=4
Device=2 CAN Access Peer Device=5
Device=2 CAN Access Peer Device=6
Device=2 CAN Access Peer Device=7
Device=3 CAN Access Peer Device=0
Device=3 CAN Access Peer Device=1
Device=3 CAN Access Peer Device=2
Device=3 CAN Access Peer Device=4
Device=3 CAN Access Peer Device=5
Device=3 CAN Access Peer Device=6
Device=3 CAN Access Peer Device=7
Device=4 CAN Access Peer Device=0
Device=4 CAN Access Peer Device=1
Device=4 CAN Access Peer Device=2
Device=4 CAN Access Peer Device=3
Device=4 CAN Access Peer Device=5
Device=4 CAN Access Peer Device=6
Device=4 CAN Access Peer Device=7
Device=5 CAN Access Peer Device=0
Device=5 CAN Access Peer Device=1
Device=5 CAN Access Peer Device=2
Device=5 CAN Access Peer Device=3
Device=5 CAN Access Peer Device=4
Device=5 CAN Access Peer Device=6
Device=5 CAN Access Peer Device=7
Device=6 CAN Access Peer Device=0
Device=6 CAN Access Peer Device=1
Device=6 CAN Access Peer Device=2
Device=6 CAN Access Peer Device=3
Device=6 CAN Access Peer Device=4
Device=6 CAN Access Peer Device=5
Device=6 CAN Access Peer Device=7
Device=7 CAN Access Peer Device=0
Device=7 CAN Access Peer Device=1
Device=7 CAN Access Peer Device=2
Device=7 CAN Access Peer Device=3
Device=7 CAN Access Peer Device=4
Device=7 CAN Access Peer Device=5
Device=7 CAN Access Peer Device=6

***NOTE: In case a device doesn't have P2P access to other one, it falls back to normal memcopy procedure.
So you can see lesser Bandwidth (GB/s) and unstable Latency (us) in those cases.

P2P Connectivity Matrix
     D\D     0     1     2     3     4     5     6     7
     0	     1     1     1     1     1     1     1     1
     1	     1     1     1     1     1     1     1     1
     2	     1     1     1     1     1     1     1     1
     3	     1     1     1     1     1     1     1     1
     4	     1     1     1     1     1     1     1     1
     5	     1     1     1     1     1     1     1     1
     6	     1     1     1     1     1     1     1     1
     7	     1     1     1     1     1     1     1     1
Unidirectional P2P=Disabled Bandwidth Matrix (GB/s)
   D\D     0      1      2      3      4      5      6      7
     0 1114.48  41.55  41.39  41.57  41.09  41.11  41.26  41.17
     1  41.59 1132.27  41.42  41.60  41.16  41.14  41.21  41.23
     2  41.55  41.57 1133.92  41.62  41.06  41.01  41.12  41.15
     3  41.48  41.54  41.56 1135.56  41.11  41.15  41.19  41.33
     4  41.29  41.23  41.17  41.35 1135.56  40.85  40.93  40.95
     5  41.30  41.17  41.10  41.33  40.78 1133.92  40.87  40.96
     6  41.18  41.05  41.13  41.32  40.67  40.80 1135.56  40.89
     7  41.35  41.50  41.21  41.25  40.86  40.83  40.97 1135.54
Unidirectional P2P=Enabled Bandwidth (P2P Writes) Matrix (GB/s)
   D\D     0      1      2      3      4      5      6      7
     0 1112.89  53.52  53.30  52.60  47.65  47.78  47.77  49.15
     1  53.25 1128.97  52.61  53.17  47.53  48.23  47.63  47.86
     2  52.89  53.15 1128.97  53.13  47.84  47.83  47.81  47.87
     3  53.02  52.87  53.03 1127.34  49.80  47.93  48.70  48.06
     4  48.57  48.85  47.10  47.94 1133.89  52.86  53.13  52.93
     5  47.77  47.89  48.18  47.68  52.95 1125.72  53.83  52.83
     6  48.15  49.61  49.20  49.14  53.28  52.40 1132.25  52.90
     7  48.23  47.45  48.16  48.20  53.05  52.61  52.51 1128.97
Bidirectional P2P=Disabled Bandwidth Matrix (GB/s)
   D\D     0      1      2      3      4      5      6      7
     0 1114.44  55.43  55.52  55.70  55.65  55.76  55.75  55.73
     1  55.87 1123.66  55.62  55.45  55.93  55.80  55.74  55.75
     2  55.75  55.61 1121.24  55.28  55.79  55.49  56.02  55.96
     3  55.72  55.64  55.51 1119.23  56.07  55.99  55.73  55.60
     4  55.43  55.80  55.52  55.47 1123.25  55.70  55.40  55.37
     5  55.64  55.41  55.36  55.24  55.45 1123.66  55.67  55.41
     6  55.15  55.34  55.31  54.96  55.40  55.16 1122.04  55.82
     7  55.29  55.31  55.53  55.46  55.34  55.32  55.56 1120.44
Bidirectional P2P=Enabled Bandwidth Matrix (GB/s)
   D\D     0      1      2      3      4      5      6      7
     0 1110.48 102.22 102.94 103.01  94.28  93.68  93.73  94.76
     1 103.11 1122.45 102.88 103.02  94.33  94.58  94.42  94.44
     2 103.09 102.30 1118.43 102.80  94.43  94.47  94.57  93.29
     3 102.86 102.86 102.39 1120.44  94.30  95.00  94.46  94.30
     4  94.34  94.59  94.46  93.65 1121.64 102.98 102.94 102.88
     5  93.65  94.51  94.44  93.80 102.95 1116.84 102.92 102.98
     6  94.47  94.44  94.47  94.49 102.18 102.91 1116.83 102.96
     7  94.46  93.51  94.03  94.72 102.88 103.07 102.98 1117.23
P2P=Disabled Latency Matrix (us)
   GPU     0      1      2      3      4      5      6      7
     0   2.07  15.08  14.85  14.74  16.25  16.23  16.22  16.33
     1  14.67   2.07  15.03  14.55  16.21  16.23  16.23  16.22
     2  14.89  15.29   2.07  14.80  16.21  16.22  16.24  16.23
     3  14.62  14.85  14.83   2.07  16.22  16.21  16.23  16.22
     4  15.45  15.48  15.49  15.45   2.07  16.25  16.24  16.26
     5  15.58  15.56  15.63  15.49  16.25   2.07  16.27  16.29
     6  15.49  15.45  15.44  15.47  16.26  16.26   2.07  16.26
     7  15.44  15.45  15.42  15.47  16.27  16.28  16.24   2.07

   CPU     0      1      2      3      4      5      6      7
     0   1.85   5.08   5.14   4.87   5.62   5.82   5.65   5.45
     1   4.93   1.84   5.18   4.90   5.67   5.83   5.73   5.62
     2   5.00   5.15   1.89   4.95   5.75   5.95   5.86   5.71
     3   4.79   4.91   5.05   1.79   5.53   5.81   5.66   5.43
     4   5.23   5.38   5.55   5.21   2.05   6.28   6.11   5.92
     5   5.44   5.64   5.81   5.43   6.19   2.12   6.29   6.07
     6   5.30   5.44   5.61   5.27   6.09   6.34   2.07   6.01
     7   5.24   5.44   5.54   5.22   6.00   6.28   6.11   2.04
P2P=Enabled Latency (P2P Writes) Matrix (us)
   GPU     0      1      2      3      4      5      6      7
     0   2.07   0.45   0.38   0.38   0.46   0.40   0.38   0.46
     1   0.40   2.07   0.46   0.46   0.39   0.47   0.47   0.40
     2   0.40   0.40   2.07   0.46   0.47   0.40   0.41   0.46
     3   0.46   0.38   0.45   2.07   0.46   0.46   0.46   0.44
     4   0.41   0.41   0.46   0.47   2.07   0.40   0.46   0.46
     5   0.41   0.41   0.42   0.41   0.48   2.07   0.40   0.39
     6   0.48   0.40   0.47   0.40   0.47   0.40   2.07   0.38
     7   0.41   0.41   0.41   0.48   0.41   0.41   0.47   2.07

   CPU     0      1      2      3      4      5      6      7
     0   1.83   1.25   1.27   1.26   1.28   1.25   1.25   1.26
     1   1.37   1.90   1.32   1.32   1.32   1.34   1.33   1.32
     2   1.42   1.35   1.95   1.37   1.36   1.39   1.35   1.35
     3   1.28   1.24   1.25   1.81   1.24   1.24   1.24   1.26
     4   1.56   1.52   1.54   1.52   2.08   1.53   1.51   1.49
     5   1.65   1.63   1.63   1.66   1.62   2.16   1.60   1.61
     6   1.59   1.55   1.54   1.58   1.54   1.57   2.08   1.53
     7   1.57   1.52   1.51   1.54   1.53   1.54   1.55   2.09

NOTE: The CUDA Samples are not meant for performance measurements. Results may vary when GPU Boost is enabled.
```

#### NCCL测试

|  |  | All2All | AllReduce | AllGather | ReduceScatter |
| --- | --- | --- | --- | --- | --- |
| bus\_bandwidth（单机）<br>GB/s（turin+八上行）<br>RTX PRO 5000 - 48G | avg | 10.6 | 15.7 | 11.1 | 8.1 |
|  | max | 26.5 | 38.4 | 29.0 | 20.3 |
| bus\_bandwidth（单机）<br>GB/s（turin+八上行）<br>RTX PRO 5000 - 72G | avg | 9.86 | 15.36 | 10.54 | 7.66 |
|  | max | 25.73 | 37.44 | 27.38 | 19.25 |

**All2All**

```shell
mpirun  --allow-run-as-root -np 8 ./build/all_2_all  -b 8 -e 2048M -f 2 -g 1
NCCL_DEBUG=INFO ./build/all_2_all -b 8 -e 2g -f 2 -g 8
```
```shell
[root@localhost build]# mpirun --allow-run-as-root -np 8 ./alltoall_perf -b 8 -e 2048M -f 2 -g 1
# nccl-tests version 2.17.6 nccl-headers=22807 nccl-library=22807
# Collective test starting: alltoall_perf
# nThread 1 nGpus 1 minBytes 8 maxBytes 2147483648 step: 2(factor) warmup iters: 1 iters: 20 agg iters: 1 validation: 1 graph: 0
#
# Using devices
#  Rank  0 Group  0 Pid 471031 on  localhost device  0 [0000:03:00] NVIDIA RTX PRO 5000 Blackwell
#  Rank  1 Group  0 Pid 471032 on  localhost device  1 [0000:64:00] NVIDIA RTX PRO 5000 Blackwell
#  Rank  2 Group  0 Pid 471033 on  localhost device  2 [0000:c3:00] NVIDIA RTX PRO 5000 Blackwell
#  Rank  3 Group  0 Pid 471034 on  localhost device  3 [0000:e3:00] NVIDIA RTX PRO 5000 Blackwell
#  Rank  4 Group  0 Pid 471035 on  localhost device  4 [0001:04:00] NVIDIA RTX PRO 5000 Blackwell
#  Rank  5 Group  0 Pid 471036 on  localhost device  5 [0001:23:00] NVIDIA RTX PRO 5000 Blackwell
#  Rank  6 Group  0 Pid 471037 on  localhost device  6 [0001:84:00] NVIDIA RTX PRO 5000 Blackwell
#  Rank  7 Group  0 Pid 471038 on  localhost device  7 [0001:e4:00] NVIDIA RTX PRO 5000 Blackwell
#
#                                                              out-of-place                       in-place          
#       size         count      type   redop    root     time   algbw   busbw  #wrong     time   algbw   busbw  #wrong 
#        (B)    (elements)                               (us)  (GB/s)  (GB/s)             (us)  (GB/s)  (GB/s)         
           0             0     float    none      -1     0.08    0.00    0.00       0     0.06    0.00    0.00    N/A
           0             0     float    none      -1     0.07    0.00    0.00       0     0.06    0.00    0.00    N/A
           0             0     float    none      -1     0.07    0.00    0.00       0     0.07    0.00    0.00    N/A
           0             0     float    none      -1     0.07    0.00    0.00       0     0.07    0.00    0.00    N/A
         128             4     float    none      -1     9.31    0.01    0.01       0     8.84    0.01    0.01    N/A
         256             8     float    none      -1     9.04    0.03    0.02       0     8.78    0.03    0.03    N/A
         512            16     float    none      -1     9.11    0.06    0.05       0     8.98    0.06    0.05    N/A
        1024            32     float    none      -1     9.19    0.11    0.10       0     8.94    0.11    0.10    N/A
        2048            64     float    none      -1     9.40    0.22    0.19       0     8.99    0.23    0.20    N/A
        4096           128     float    none      -1     9.10    0.45    0.39       0     9.55    0.43    0.38    N/A
        8192           256     float    none      -1    10.74    0.76    0.67       0    10.50    0.78    0.68    N/A
       16384           512     float    none      -1    12.69    1.29    1.13       0    12.64    1.30    1.13    N/A
       32768          1024     float    none      -1    17.00    1.93    1.69       0    16.92    1.94    1.69    N/A
       65536          2048     float    none      -1    25.85    2.54    2.22       0    25.50    2.57    2.25    N/A
      131072          4096     float    none      -1    42.92    3.05    2.67       0    42.40    3.09    2.71    N/A
      262144          8192     float    none      -1    76.39    3.43    3.00       0    76.04    3.45    3.02    N/A
      524288         16384     float    none      -1    36.79   14.25   12.47       0    36.36   14.42   12.62    N/A
     1048576         32768     float    none      -1    59.40   17.65   15.45       0    58.79   17.84   15.61    N/A
     2097152         65536     float    none      -1   104.09   20.15   17.63       0   104.57   20.05   17.55    N/A
     4194304        131072     float    none      -1   182.86   22.94   20.07       0   183.11   22.91   20.04    N/A
     8388608        262144     float    none      -1   333.33   25.17   22.02       0   336.86   24.90   21.79    N/A
    16777216        524288     float    none      -1   633.20   26.50   23.18       0   638.66   26.27   22.99    N/A
    33554432       1048576     float    none      -1  1227.71   27.33   23.91       0  1232.08   27.23   23.83    N/A
    67108864       2097152     float    none      -1  2268.22   29.59   25.89       0  2222.15   30.20   26.42    N/A
   134217728       4194304     float    none      -1  4474.26   30.00   26.25       0  4345.10   30.89   27.03    N/A
   268435456       8388608     float    none      -1  8887.40   30.20   26.43       0  8645.30   31.05   27.17    N/A
   536870912      16777216     float    none      -1  17728.1   30.28   26.50       0  17211.4   31.19   27.29    N/A
  1073741824      33554432     float    none      -1  35411.3   30.32   26.53       0  34337.4   31.27   27.36    N/A
  2147483648      67108864     float    none      -1  70833.3   30.32   26.53       0  68629.5   31.29   27.38    N/A
# Out of bounds values : 0 OK
# Avg bus bandwidth    : 10.5918 
#
# Collective test concluded: alltoall_perf

[root@localhost build]# 
```
```shell
# nccl-tests version 2.17.6 nccl-headers=22807 nccl-library=22808
# Collective test starting: alltoall_perf
# nThread 1 nGpus 1 minBytes 8 maxBytes 2147483648 step: 2(factor) warmup iters: 1 iters: 20 agg iters: 1 validation: 1 graph: 0
#
# Using devices
#  Rank  0 Group  0 Pid    894 on  localhost device  0 [0000:03:00] NVIDIA Graphics Device
#  Rank  1 Group  0 Pid    895 on  localhost device  1 [0000:64:00] NVIDIA Graphics Device
#  Rank  2 Group  0 Pid    896 on  localhost device  2 [0000:c3:00] NVIDIA Graphics Device
#  Rank  3 Group  0 Pid    897 on  localhost device  3 [0000:e3:00] NVIDIA Graphics Device
#  Rank  4 Group  0 Pid    898 on  localhost device  4 [0001:04:00] NVIDIA Graphics Device
#  Rank  5 Group  0 Pid    899 on  localhost device  5 [0001:23:00] NVIDIA Graphics Device
#  Rank  6 Group  0 Pid    900 on  localhost device  6 [0001:84:00] NVIDIA Graphics Device
#  Rank  7 Group  0 Pid    902 on  localhost device  7 [0001:e4:00] NVIDIA Graphics Device
#
#                                                              out-of-place                       in-place          
#       size         count      type   redop    root     time   algbw   busbw  #wrong     time   algbw   busbw  #wrong 
#        (B)    (elements)                               (us)  (GB/s)  (GB/s)             (us)  (GB/s)  (GB/s)         
           0             0     float    none      -1     0.60    0.00    0.00       0     0.20    0.00    0.00    N/A
           0             0     float    none      -1     0.17    0.00    0.00       0     0.18    0.00    0.00    N/A
           0             0     float    none      -1     0.14    0.00    0.00       0     0.14    0.00    0.00    N/A
           0             0     float    none      -1     0.15    0.00    0.00       0     0.15    0.00    0.00    N/A
         128             4     float    none      -1    11.07    0.01    0.01       0     9.23    0.01    0.01    N/A
         256             8     float    none      -1     9.26    0.03    0.02       0     9.15    0.03    0.02    N/A
         512            16     float    none      -1     9.59    0.05    0.05       0     9.60    0.05    0.05    N/A
        1024            32     float    none      -1     9.63    0.11    0.09       0     9.45    0.11    0.09    N/A
        2048            64     float    none      -1     9.73    0.21    0.18       0     9.71    0.21    0.18    N/A
        4096           128     float    none      -1     9.84    0.42    0.36       0     9.67    0.42    0.37    N/A
        8192           256     float    none      -1    10.82    0.76    0.66       0    10.80    0.76    0.66    N/A
       16384           512     float    none      -1    13.41    1.22    1.07       0    13.14    1.25    1.09    N/A
       32768          1024     float    none      -1    18.00    1.82    1.59       0    17.65    1.86    1.62    N/A
       65536          2048     float    none      -1    28.74    2.28    2.00       0    26.60    2.46    2.16    N/A
      131072          4096     float    none      -1    45.02    2.91    2.55       0    44.88    2.92    2.56    N/A
      262144          8192     float    none      -1    81.17    3.23    2.83       0    82.23    3.19    2.79    N/A
      524288         16384     float    none      -1    40.45   12.96   11.34       0    39.19   13.38   11.71    N/A
     1048576         32768     float    none      -1    66.13   15.86   13.87       0    65.01   16.13   14.11    N/A
     2097152         65536     float    none      -1   115.64   18.13   15.87       0   114.67   18.29   16.00    N/A
     4194304        131072     float    none      -1   202.67   20.70   18.11       0   203.81   20.58   18.01    N/A
     8388608        262144     float    none      -1   354.08   23.69   20.73       0   365.55   22.95   20.08    N/A
    16777216        524288     float    none      -1   670.57   25.02   21.89       0   679.73   24.68   21.60    N/A
    33554432       1048576     float    none      -1  1307.91   25.66   22.45       0  1312.25   25.57   22.37    N/A
    67108864       2097152     float    none      -1  2428.72   27.63   24.18       0  2376.57   28.24   24.71    N/A
   134217728       4194304     float    none      -1  4772.39   28.12   24.61       0  4661.02   28.80   25.20    N/A
   268435456       8388608     float    none      -1  9483.64   28.31   24.77       0  9235.32   29.07   25.43    N/A
   536870912      16777216     float    none      -1  18869.0   28.45   24.90       0  18338.8   29.28   25.62    N/A
  1073741824      33554432     float    none      -1  37631.2   28.53   24.97       0  36577.7   29.36   25.69    N/A
  2147483648      67108864     float    none      -1  75248.4   28.54   24.97       0  73042.1   29.40   25.73    N/A
# Out of bounds values : 0 OK
# Avg bus bandwidth    : 9.86071 
#
# Collective test concluded: alltoall_perf
```

**AllReduce**

```shell
mpirun -x NCCL_SHM_DISABLE=0 NCCL_P2P_LEVEL=SYS --allow-run-as-root -np 8 ./build/all_reduce_perf  -b 8 -e 2048M -f 2 -g 1
NCCL_DEBUG=INFO NCCL_P2P_LEVEL=SYS ./build/all_reduce_perf -b 8 -e 2g -f 2 -g 8
```
```shell
[root@localhost build]# mpirun -x NCCL_SHM_DISABLE=0 -x NCCL_P2P_LEVEL=SYS --allow-run-as-root -np 8 ./all_reduce_perf -b 8 -e 2048M -f 2 -g 1
# nccl-tests version 2.17.6 nccl-headers=22807 nccl-library=22807
# Collective test starting: all_reduce_perf
# nThread 1 nGpus 1 minBytes 8 maxBytes 2147483648 step: 2(factor) warmup iters: 1 iters: 20 agg iters: 1 validation: 1 graph: 0
#
# Using devices
#  Rank  0 Group  0 Pid 473115 on  localhost device  0 [0000:03:00] NVIDIA RTX PRO 5000 Blackwell
#  Rank  1 Group  0 Pid 473116 on  localhost device  1 [0000:64:00] NVIDIA RTX PRO 5000 Blackwell
#  Rank  2 Group  0 Pid 473117 on  localhost device  2 [0000:c3:00] NVIDIA RTX PRO 5000 Blackwell
#  Rank  3 Group  0 Pid 473118 on  localhost device  3 [0000:e3:00] NVIDIA RTX PRO 5000 Blackwell
#  Rank  4 Group  0 Pid 473119 on  localhost device  4 [0001:04:00] NVIDIA RTX PRO 5000 Blackwell
#  Rank  5 Group  0 Pid 473120 on  localhost device  5 [0001:23:00] NVIDIA RTX PRO 5000 Blackwell
#  Rank  6 Group  0 Pid 473121 on  localhost device  6 [0001:84:00] NVIDIA RTX PRO 5000 Blackwell
#  Rank  7 Group  0 Pid 473122 on  localhost device  7 [0001:e4:00] NVIDIA RTX PRO 5000 Blackwell
#
#                                                              out-of-place                       in-place          
#       size         count      type   redop    root     time   algbw   busbw  #wrong     time   algbw   busbw  #wrong 
#        (B)    (elements)                               (us)  (GB/s)  (GB/s)             (us)  (GB/s)  (GB/s)         
           8             2     float     sum      -1    12.91    0.00    0.00       0    13.32    0.00    0.00       0
          16             4     float     sum      -1    12.94    0.00    0.00       0    13.16    0.00    0.00       0
          32             8     float     sum      -1    13.55    0.00    0.00       0    13.52    0.00    0.00       0
          64            16     float     sum      -1    15.21    0.00    0.01       0    15.58    0.00    0.01       0
         128            32     float     sum      -1    16.51    0.01    0.01       0    16.14    0.01    0.01       0
         256            64     float     sum      -1    16.62    0.02    0.03       0    16.56    0.02    0.03       0
         512           128     float     sum      -1    16.50    0.03    0.05       0    16.66    0.03    0.05       0
        1024           256     float     sum      -1    16.86    0.06    0.11       0    16.62    0.06    0.11       0
        2048           512     float     sum      -1    16.94    0.12    0.21       0    16.89    0.12    0.21       0
        4096          1024     float     sum      -1    40.58    0.10    0.18       0    40.19    0.10    0.18       0
        8192          2048     float     sum      -1    42.05    0.19    0.34       0    41.23    0.20    0.35       0
       16384          4096     float     sum      -1    43.53    0.38    0.66       0    42.35    0.39    0.68       0
       32768          8192     float     sum      -1    43.86    0.75    1.31       0    42.72    0.77    1.34       0
       65536         16384     float     sum      -1    45.18    1.45    2.54       0    44.24    1.48    2.59       0
      131072         32768     float     sum      -1    46.42    2.82    4.94       0    45.33    2.89    5.06       0
      262144         65536     float     sum      -1    51.61    5.08    8.89       0    51.51    5.09    8.91       0
      524288        131072     float     sum      -1    63.54    8.25   14.44       0    62.88    8.34   14.59       0
     1048576        262144     float     sum      -1    85.17   12.31   21.54       0    82.24   12.75   22.31       0
     2097152        524288     float     sum      -1   114.06   18.39   32.18       0   111.04   18.89   33.05       0
     4194304       1048576     float     sum      -1   194.12   21.61   37.81       0   197.62   21.22   37.14       0
     8388608       2097152     float     sum      -1   382.17   21.95   38.41       0   382.50   21.93   38.38       0
    16777216       4194304     float     sum      -1   769.51   21.80   38.15       0   767.66   21.85   38.25       0
    33554432       8388608     float     sum      -1  1560.80   21.50   37.62       0  1555.57   21.57   37.75       0
    67108864      16777216     float     sum      -1  3103.26   21.63   37.84       0  3098.68   21.66   37.90       0
   134217728      33554432     float     sum      -1  6282.21   21.36   37.39       0  6240.03   21.51   37.64       0
   268435456      67108864     float     sum      -1  12580.4   21.34   37.34       0  12552.2   21.39   37.42       0
   536870912     134217728     float     sum      -1  25584.0   20.98   36.72       0  25553.6   21.01   36.77       0
  1073741824     268435456     float     sum      -1  53956.6   19.90   34.83       0  53789.7   19.96   34.93       0
  2147483648     536870912     float     sum      -1   119382   17.99   31.48       0   119266   18.01   31.51       0
# Out of bounds values : 0 OK
# Avg bus bandwidth    : 15.728 
#
# Collective test concluded: all_reduce_perf

[root@localhost build]# 
```
```shell

localhost:2310:2364 [6] NCCL INFO Channel 00/0 : 6[6] -> 7[7] via P2P/direct pointer
localhost:2310:2363 [7] NCCL INFO Channel 00/0 : 7[7] -> 0[0] via P2P/direct pointer
localhost:2310:2367 [3] NCCL INFO Channel 00/0 : 3[3] -> 4[4] via P2P/direct pointer
localhost:2310:2365 [5] NCCL INFO Channel 00/0 : 5[5] -> 6[6] via P2P/direct pointer
localhost:2310:2370 [0] NCCL INFO Channel 00/0 : 0[0] -> 1[1] via P2P/direct pointer
localhost:2310:2369 [1] NCCL INFO Channel 00/0 : 1[1] -> 2[2] via P2P/direct pointer
localhost:2310:2368 [2] NCCL INFO Channel 00/0 : 2[2] -> 3[3] via P2P/direct pointer
localhost:2310:2364 [6] NCCL INFO Channel 01/0 : 6[6] -> 7[7] via P2P/direct pointer
localhost:2310:2367 [3] NCCL INFO Channel 01/0 : 3[3] -> 4[4] via P2P/direct pointer
localhost:2310:2366 [4] NCCL INFO Channel 00/0 : 4[4] -> 5[5] via P2P/direct pointer
localhost:2310:2370 [0] NCCL INFO Channel 01/0 : 0[0] -> 1[1] via P2P/direct pointer
localhost:2310:2365 [5] NCCL INFO Channel 01/0 : 5[5] -> 6[6] via P2P/direct pointer
localhost:2310:2368 [2] NCCL INFO Channel 01/0 : 2[2] -> 3[3] via P2P/direct pointer
localhost:2310:2369 [1] NCCL INFO Channel 01/0 : 1[1] -> 2[2] via P2P/direct pointer
localhost:2310:2363 [7] NCCL INFO Channel 01/0 : 7[7] -> 0[0] via P2P/direct pointer
localhost:2310:2366 [4] NCCL INFO Channel 01/0 : 4[4] -> 5[5] via P2P/direct pointer
localhost:2310:2364 [6] NCCL INFO Connected all rings, use ring PXN 0 GDR 1
localhost:2310:2370 [0] NCCL INFO Connected all rings, use ring PXN 0 GDR 1
localhost:2310:2367 [3] NCCL INFO Connected all rings, use ring PXN 0 GDR 1
localhost:2310:2363 [7] NCCL INFO Connected all rings, use ring PXN 0 GDR 1
localhost:2310:2369 [1] NCCL INFO Connected all rings, use ring PXN 0 GDR 1
localhost:2310:2366 [4] NCCL INFO Connected all rings, use ring PXN 0 GDR 1
localhost:2310:2368 [2] NCCL INFO Connected all rings, use ring PXN 0 GDR 1
localhost:2310:2365 [5] NCCL INFO Connected all rings, use ring PXN 0 GDR 1
#
#                                                              out-of-place                       in-place
#       size         count      type   redop    root     time   algbw   busbw  #wrong     time   algbw   busbw  #wrong
#        (B)    (elements)                               (us)  (GB/s)  (GB/s)             (us)  (GB/s)  (GB/s)
           8             2     float     sum      -1    26.42    0.00    0.00       0    25.78    0.00    0.00       0
          16             4     float     sum      -1    25.80    0.00    0.00       0    25.91    0.00    0.00       0
          32             8     float     sum      -1    25.89    0.00    0.00       0    25.77    0.00    0.00       0
          64            16     float     sum      -1    25.84    0.00    0.00       0    26.08    0.00    0.00       0
         128            32     float     sum      -1    25.80    0.00    0.01       0    25.80    0.00    0.01       0
         256            64     float     sum      -1    25.90    0.01    0.02       0    25.93    0.01    0.02       0
         512           128     float     sum      -1    25.90    0.02    0.03       0    25.82    0.02    0.03       0
        1024           256     float     sum      -1    25.82    0.04    0.07       0    25.92    0.04    0.07       0
        2048           512     float     sum      -1    25.87    0.08    0.14       0    25.88    0.08    0.14       0
        4096          1024     float     sum      -1    44.96    0.09    0.16       0    44.31    0.09    0.16       0
        8192          2048     float     sum      -1    46.04    0.18    0.31       0    45.06    0.18    0.32       0
       16384          4096     float     sum      -1    47.25    0.35    0.61       0    46.28    0.35    0.62       0
       32768          8192     float     sum      -1    47.88    0.68    1.20       0    46.94    0.70    1.22       0
       65536         16384     float     sum      -1    49.54    1.32    2.32       0    48.54    1.35    2.36       0
      131072         32768     float     sum      -1    50.65    2.59    4.53       0    49.44    2.65    4.64       0
      262144         65536     float     sum      -1    55.13    4.76    8.32       0    54.68    4.79    8.39       0
      524288        131072     float     sum      -1    67.11    7.81   13.67       0    66.07    7.94   13.89       0
     1048576        262144     float     sum      -1    88.21   11.89   20.80       0    84.70   12.38   21.66       0
     2097152        524288     float     sum      -1   122.33   17.14   30.00       0   115.11   18.22   31.88       0
     4194304       1048576     float     sum      -1   208.21   20.14   35.25       0   208.66   20.10   35.18       0
     8388608       2097152     float     sum      -1   393.71   21.31   37.29       0   395.60   21.21   37.11       0
    16777216       4194304     float     sum      -1   783.29   21.42   37.48       0   782.52   21.44   37.52       0
    33554432       8388608     float     sum      -1  1579.44   21.24   37.18       0  1567.37   21.41   37.46       0
    67108864      16777216     float     sum      -1  3136.92   21.39   37.44       0  3114.81   21.55   37.70       0
   134217728      33554432     float     sum      -1  6293.19   21.33   37.32       0  6265.58   21.42   37.49       0
   268435456      67108864     float     sum      -1  12643.2   21.23   37.16       0  12565.7   21.36   37.38       0
   536870912     134217728     float     sum      -1  25790.9   20.82   36.43       0  25603.0   20.97   36.70       0
  1073741824     268435456     float     sum      -1  54366.0   19.75   34.56       0  54233.8   19.80   34.65       0
  2147483648     536870912     float     sum      -1   120776   17.78   31.12       0   120712   17.79   31.13       0
localhost:2310:2310 [0] NCCL INFO comm 0x564407dfc800 rank 0 nranks 8 cudaDev 0 busId 3000 - Destroy COMPLETE
localhost:2310:2310 [7] NCCL INFO comm 0x5644085374a0 rank 7 nranks 8 cudaDev 7 busId 1e4000 - Destroy COMPLETE
localhost:2310:2310 [6] NCCL INFO comm 0x56440842ee40 rank 6 nranks 8 cudaDev 6 busId 184000 - Destroy COMPLETE
localhost:2310:2310 [5] NCCL INFO comm 0x5644083267e0 rank 5 nranks 8 cudaDev 5 busId 123000 - Destroy COMPLETE
localhost:2310:2310 [4] NCCL INFO comm 0x56440821e180 rank 4 nranks 8 cudaDev 4 busId 104000 - Destroy COMPLETE
localhost:2310:2310 [3] NCCL INFO comm 0x564408115b20 rank 3 nranks 8 cudaDev 3 busId e3000 - Destroy COMPLETE
localhost:2310:2310 [2] NCCL INFO comm 0x56440800d4c0 rank 2 nranks 8 cudaDev 2 busId c3000 - Destroy COMPLETE
localhost:2310:2310 [1] NCCL INFO comm 0x564407f04e60 rank 1 nranks 8 cudaDev 1 busId 64000 - Destroy COMPLETE
# Out of bounds values : 0 OK
# Avg bus bandwidth    : 15.3648
#
# Collective test concluded: all_reduce_perf
#

localhost:2310:2310 [7] NCCL INFO ENV/Plugin: Closing env plugin ncclEnvDefault
```

**AllGather**

```shell
mpirun  --allow-run-as-root -np 8 ./build/all_gather_perf  -b 8 -e 2048M -f 2 -g 1
```
```shell
[root@localhost build]# mpirun --allow-run-as-root -np 8 ./all_gather_perf -b 8 -e 2048M -f 2 -g 1
# nccl-tests version 2.17.6 nccl-headers=22807 nccl-library=22807
# Collective test starting: all_gather_perf
# nThread 1 nGpus 1 minBytes 8 maxBytes 2147483648 step: 2(factor) warmup iters: 1 iters: 20 agg iters: 1 validation: 1 graph: 0
#
# Using devices
#  Rank  0 Group  0 Pid 471923 on  localhost device  0 [0000:03:00] NVIDIA RTX PRO 5000 Blackwell
#  Rank  1 Group  0 Pid 471924 on  localhost device  1 [0000:64:00] NVIDIA RTX PRO 5000 Blackwell
#  Rank  2 Group  0 Pid 471925 on  localhost device  2 [0000:c3:00] NVIDIA RTX PRO 5000 Blackwell
#  Rank  3 Group  0 Pid 471926 on  localhost device  3 [0000:e3:00] NVIDIA RTX PRO 5000 Blackwell
#  Rank  4 Group  0 Pid 471927 on  localhost device  4 [0001:04:00] NVIDIA RTX PRO 5000 Blackwell
#  Rank  5 Group  0 Pid 471928 on  localhost device  5 [0001:23:00] NVIDIA RTX PRO 5000 Blackwell
#  Rank  6 Group  0 Pid 471929 on  localhost device  6 [0001:84:00] NVIDIA RTX PRO 5000 Blackwell
#  Rank  7 Group  0 Pid 471930 on  localhost device  7 [0001:e4:00] NVIDIA RTX PRO 5000 Blackwell
#
#                                                              out-of-place                       in-place          
#       size         count      type   redop    root     time   algbw   busbw  #wrong     time   algbw   busbw  #wrong 
#        (B)    (elements)                               (us)  (GB/s)  (GB/s)             (us)  (GB/s)  (GB/s)         
           0             0     float    none      -1     0.10    0.00    0.00       0     0.06    0.00    0.00       0
           0             0     float    none      -1     0.07    0.00    0.00       0     0.07    0.00    0.00       0
           0             0     float    none      -1     0.07    0.00    0.00       0     0.09    0.00    0.00       0
           0             0     float    none      -1     0.09    0.00    0.00       0     0.09    0.00    0.00       0
         128             4     float    none      -1    17.03    0.01    0.01       0    17.08    0.01    0.01       0
         256             8     float    none      -1    17.13    0.01    0.01       0    17.00    0.02    0.01       0
         512            16     float    none      -1    17.42    0.03    0.03       0    17.23    0.03    0.03       0
        1024            32     float    none      -1    17.70    0.06    0.05       0    17.64    0.06    0.05       0
        2048            64     float    none      -1    17.73    0.12    0.10       0    17.55    0.12    0.10       0
        4096           128     float    none      -1    37.44    0.11    0.10       0    37.39    0.11    0.10       0
        8192           256     float    none      -1    37.79    0.22    0.19       0    37.91    0.22    0.19       0
       16384           512     float    none      -1    39.27    0.42    0.37       0    38.90    0.42    0.37       0
       32768          1024     float    none      -1    40.40    0.81    0.71       0    39.75    0.82    0.72       0
       65536          2048     float    none      -1    40.31    1.63    1.42       0    39.83    1.65    1.44       0
      131072          4096     float    none      -1    41.66    3.15    2.75       0    39.76    3.30    2.88       0
      262144          8192     float    none      -1    42.55    6.16    5.39       0    42.14    6.22    5.44       0
      524288         16384     float    none      -1    55.12    9.51    8.32       0    54.91    9.55    8.35       0
     1048576         32768     float    none      -1    83.73   12.52   10.96       0    82.42   12.72   11.13       0
     2097152         65536     float    none      -1   109.73   19.11   16.72       0   109.10   19.22   16.82       0
     4194304        131072     float    none      -1   177.49   23.63   20.68       0   177.74   23.60   20.65       0
     8388608        262144     float    none      -1   292.77   28.65   25.07       0   292.22   28.71   25.12       0
    16777216        524288     float    none      -1   539.42   31.10   27.21       0   539.02   31.13   27.23       0
    33554432       1048576     float    none      -1  1019.26   32.92   28.81       0  1018.79   32.94   28.82       0
    67108864       2097152     float    none      -1  2031.02   33.04   28.91       0  2028.39   33.08   28.95       0
   134217728       4194304     float    none      -1  4055.88   33.09   28.96       0  4049.99   33.14   29.00       0
   268435456       8388608     float    none      -1  8095.89   33.16   29.01       0  8088.69   33.19   29.04       0
   536870912      16777216     float    none      -1  16182.4   33.18   29.03       0  16167.1   33.21   29.06       0
  1073741824      33554432     float    none      -1  32355.1   33.19   29.04       0  32319.9   33.22   29.07       0
  2147483648      67108864     float    none      -1  64690.5   33.20   29.05       0  64645.4   33.22   29.07       0
# Out of bounds values : 0 OK
# Avg bus bandwidth    : 11.1472 
#
# Collective test concluded: all_gather_perf
```
```shell
# nccl-tests version 2.17.6 nccl-headers=22807 nccl-library=22808
# Collective test starting: all_gather_perf
# nThread 1 nGpus 1 minBytes 8 maxBytes 2147483648 step: 2(factor) warmup iters: 1 iters: 20 agg iters: 1 validation: 1 graph: 0
#
# Using devices
#  Rank  0 Group  0 Pid   1101 on  localhost device  0 [0000:03:00] NVIDIA Graphics Device
#  Rank  1 Group  0 Pid   1102 on  localhost device  1 [0000:64:00] NVIDIA Graphics Device
#  Rank  2 Group  0 Pid   1103 on  localhost device  2 [0000:c3:00] NVIDIA Graphics Device
#  Rank  3 Group  0 Pid   1104 on  localhost device  3 [0000:e3:00] NVIDIA Graphics Device
#  Rank  4 Group  0 Pid   1105 on  localhost device  4 [0001:04:00] NVIDIA Graphics Device
#  Rank  5 Group  0 Pid   1106 on  localhost device  5 [0001:23:00] NVIDIA Graphics Device
#  Rank  6 Group  0 Pid   1107 on  localhost device  6 [0001:84:00] NVIDIA Graphics Device
#  Rank  7 Group  0 Pid   1109 on  localhost device  7 [0001:e4:00] NVIDIA Graphics Device
#
#                                                              out-of-place                       in-place          
#       size         count      type   redop    root     time   algbw   busbw  #wrong     time   algbw   busbw  #wrong 
#        (B)    (elements)                               (us)  (GB/s)  (GB/s)             (us)  (GB/s)  (GB/s)         
           0             0     float    none      -1     0.17    0.00    0.00       0     0.31    0.00    0.00       0
           0             0     float    none      -1     0.12    0.00    0.00       0     0.12    0.00    0.00       0
           0             0     float    none      -1     0.11    0.00    0.00       0     0.40    0.00    0.00       0
           0             0     float    none      -1     0.38    0.00    0.00       0     0.26    0.00    0.00       0
         128             4     float    none      -1    17.77    0.01    0.01       0    17.20    0.01    0.01       0
         256             8     float    none      -1    17.27    0.01    0.01       0    17.22    0.01    0.01       0
         512            16     float    none      -1    17.82    0.03    0.03       0    17.91    0.03    0.03       0
        1024            32     float    none      -1    18.01    0.06    0.05       0    17.61    0.06    0.05       0
        2048            64     float    none      -1    18.96    0.11    0.09       0    18.43    0.11    0.10       0
        4096           128     float    none      -1    39.28    0.10    0.09       0    39.00    0.11    0.09       0
        8192           256     float    none      -1    39.70    0.21    0.18       0    39.79    0.21    0.18       0
       16384           512     float    none      -1    40.93    0.40    0.35       0    40.49    0.40    0.35       0
       32768          1024     float    none      -1    41.36    0.79    0.69       0    41.37    0.79    0.69       0
       65536          2048     float    none      -1    41.55    1.58    1.38       0    41.36    1.58    1.39       0
      131072          4096     float    none      -1    42.35    3.09    2.71       0    41.22    3.18    2.78       0
      262144          8192     float    none      -1    43.81    5.98    5.24       0    44.09    5.95    5.20       0
      524288         16384     float    none      -1    58.25    9.00    7.88       0    57.53    9.11    7.97       0
     1048576         32768     float    none      -1    87.12   12.04   10.53       0    87.67   11.96   10.46       0
     2097152         65536     float    none      -1   114.35   18.34   16.05       0   113.43   18.49   16.18       0
     4194304        131072     float    none      -1   186.22   22.52   19.71       0   185.55   22.61   19.78       0
     8388608        262144     float    none      -1   309.34   27.12   23.73       0   309.64   27.09   23.70       0
    16777216        524288     float    none      -1   571.68   29.35   25.68       0   571.51   29.36   25.69       0
    33554432       1048576     float    none      -1  1078.64   31.11   27.22       0  1078.42   31.11   27.23       0
    67108864       2097152     float    none      -1  2152.88   31.17   27.28       0  2151.69   31.19   27.29       0
   134217728       4194304     float    none      -1  4305.09   31.18   27.28       0  4299.25   31.22   27.32       0
   268435456       8388608     float    none      -1  8599.19   31.22   27.31       0  8591.88   31.24   27.34       0
   536870912      16777216     float    none      -1  17193.6   31.23   27.32       0  17168.4   31.27   27.36       0
  1073741824      33554432     float    none      -1  34365.0   31.25   27.34       0  34336.4   31.27   27.36       0
  2147483648      67108864     float    none      -1  68713.9   31.25   27.35       0  68639.3   31.29   27.38       0
# Out of bounds values : 0 OK
# Avg bus bandwidth    : 10.5419 
#
# Collective test concluded: all_gather_perf
```

**ReduceScatter**

```shell
mpirun  --allow-run-as-root -np 8 ./build/reduce_scatter_perf  -b 8 -e 2048M -f 2 -g 1
```
```shell
[root@localhost build]# mpirun --allow-run-as-root -np 8 ./reduce_scatter_perf -b 8 -e 2048M -f 2 -g 1
# nccl-tests version 2.17.6 nccl-headers=22807 nccl-library=22807
# Collective test starting: reduce_scatter_perf
# nThread 1 nGpus 1 minBytes 8 maxBytes 2147483648 step: 2(factor) warmup iters: 1 iters: 20 agg iters: 1 validation: 1 graph: 0
#
# Using devices
#  Rank  0 Group  0 Pid 472201 on  localhost device  0 [0000:03:00] NVIDIA RTX PRO 5000 Blackwell
#  Rank  1 Group  0 Pid 472202 on  localhost device  1 [0000:64:00] NVIDIA RTX PRO 5000 Blackwell
#  Rank  2 Group  0 Pid 472203 on  localhost device  2 [0000:c3:00] NVIDIA RTX PRO 5000 Blackwell
#  Rank  3 Group  0 Pid 472204 on  localhost device  3 [0000:e3:00] NVIDIA RTX PRO 5000 Blackwell
#  Rank  4 Group  0 Pid 472205 on  localhost device  4 [0001:04:00] NVIDIA RTX PRO 5000 Blackwell
#  Rank  5 Group  0 Pid 472206 on  localhost device  5 [0001:23:00] NVIDIA RTX PRO 5000 Blackwell
#  Rank  6 Group  0 Pid 472207 on  localhost device  6 [0001:84:00] NVIDIA RTX PRO 5000 Blackwell
#  Rank  7 Group  0 Pid 472208 on  localhost device  7 [0001:e4:00] NVIDIA RTX PRO 5000 Blackwell
#
#                                                              out-of-place                       in-place          
#       size         count      type   redop    root     time   algbw   busbw  #wrong     time   algbw   busbw  #wrong 
#        (B)    (elements)                               (us)  (GB/s)  (GB/s)             (us)  (GB/s)  (GB/s)         
           0             0     float     sum      -1     0.07    0.00    0.00       0     0.07    0.00    0.00       0
           0             0     float     sum      -1     0.07    0.00    0.00       0     0.07    0.00    0.00       0
           0             0     float     sum      -1     0.07    0.00    0.00       0     0.09    0.00    0.00       0
           0             0     float     sum      -1     0.11    0.00    0.00       0     0.09    0.00    0.00       0
         128             4     float     sum      -1    16.80    0.01    0.01       0    16.90    0.01    0.01       0
         256             8     float     sum      -1    16.61    0.02    0.01       0    16.57    0.02    0.01       0
         512            16     float     sum      -1    17.01    0.03    0.03       0    17.19    0.03    0.03       0
        1024            32     float     sum      -1    16.80    0.06    0.05       0    17.13    0.06    0.05       0
        2048            64     float     sum      -1    17.56    0.12    0.10       0    17.85    0.11    0.10       0
        4096           128     float     sum      -1    36.38    0.11    0.10       0    36.24    0.11    0.10       0
        8192           256     float     sum      -1    37.28    0.22    0.19       0    36.84    0.22    0.19       0
       16384           512     float     sum      -1    38.15    0.43    0.38       0    38.10    0.43    0.38       0
       32768          1024     float     sum      -1    39.00    0.84    0.74       0    38.85    0.84    0.74       0
       65536          2048     float     sum      -1    45.44    1.44    1.26       0    45.88    1.43    1.25       0
      131072          4096     float     sum      -1    45.42    2.89    2.52       0    45.83    2.86    2.50       0
      262144          8192     float     sum      -1    47.79    5.49    4.80       0    47.77    5.49    4.80       0
      524288         16384     float     sum      -1    65.19    8.04    7.04       0    65.09    8.06    7.05       0
     1048576         32768     float     sum      -1   102.51   10.23    8.95       0   102.26   10.25    8.97       0
     2097152         65536     float     sum      -1   139.53   15.03   13.15       0   139.26   15.06   13.18       0
     4194304        131072     float     sum      -1   236.53   17.73   15.52       0   237.60   17.65   15.45       0
     8388608        262144     float     sum      -1   407.07   20.61   18.03       0   405.72   20.68   18.09       0
    16777216        524288     float     sum      -1   764.35   21.95   19.21       0   764.23   21.95   19.21       0
    33554432       1048576     float     sum      -1  1459.86   22.98   20.11       0  1459.73   22.99   20.11       0
    67108864       2097152     float     sum      -1  2909.94   23.06   20.18       0  2908.71   23.07   20.19       0
   134217728       4194304     float     sum      -1  5807.85   23.11   20.22       0  5808.08   23.11   20.22       0
   268435456       8388608     float     sum      -1  11597.2   23.15   20.25       0  11597.0   23.15   20.25       0
   536870912      16777216     float     sum      -1  23164.5   23.18   20.28       0  23163.9   23.18   20.28       0
  1073741824      33554432     float     sum      -1  46294.4   23.19   20.29       0  46311.3   23.19   20.29       0
  2147483648      67108864     float     sum      -1  92585.0   23.19   20.30       0  92589.6   23.19   20.29       0
# Out of bounds values : 0 OK
# Avg bus bandwidth    : 8.05959 
#
# Collective test concluded: reduce_scatter_perf
```
```shell
# nccl-tests version 2.17.6 nccl-headers=22807 nccl-library=22808
# Collective test starting: reduce_scatter_perf
# nThread 1 nGpus 1 minBytes 8 maxBytes 2147483648 step: 2(factor) warmup iters: 1 iters: 20 agg iters: 1 validation: 1 graph: 0
#
# Using devices
#  Rank  0 Group  0 Pid   1194 on  localhost device  0 [0000:03:00] NVIDIA Graphics Device
#  Rank  1 Group  0 Pid   1195 on  localhost device  1 [0000:64:00] NVIDIA Graphics Device
#  Rank  2 Group  0 Pid   1196 on  localhost device  2 [0000:c3:00] NVIDIA Graphics Device
#  Rank  3 Group  0 Pid   1197 on  localhost device  3 [0000:e3:00] NVIDIA Graphics Device
#  Rank  4 Group  0 Pid   1198 on  localhost device  4 [0001:04:00] NVIDIA Graphics Device
#  Rank  5 Group  0 Pid   1199 on  localhost device  5 [0001:23:00] NVIDIA Graphics Device
#  Rank  6 Group  0 Pid   1200 on  localhost device  6 [0001:84:00] NVIDIA Graphics Device
#  Rank  7 Group  0 Pid   1202 on  localhost device  7 [0001:e4:00] NVIDIA Graphics Device
#
#                                                              out-of-place                       in-place          
#       size         count      type   redop    root     time   algbw   busbw  #wrong     time   algbw   busbw  #wrong 
#        (B)    (elements)                               (us)  (GB/s)  (GB/s)             (us)  (GB/s)  (GB/s)         
           0             0     float     sum      -1     0.18    0.00    0.00       0     0.13    0.00    0.00       0
           0             0     float     sum      -1     0.12    0.00    0.00       0     0.12    0.00    0.00       0
           0             0     float     sum      -1     0.12    0.00    0.00       0     0.45    0.00    0.00       0
           0             0     float     sum      -1     0.69    0.00    0.00       0     0.30    0.00    0.00       0
         128             4     float     sum      -1    18.21    0.01    0.01       0    18.01    0.01    0.01       0
         256             8     float     sum      -1    17.93    0.01    0.01       0    17.97    0.01    0.01       0
         512            16     float     sum      -1    18.32    0.03    0.02       0    18.55    0.03    0.02       0
        1024            32     float     sum      -1    18.38    0.06    0.05       0    18.68    0.05    0.05       0
        2048            64     float     sum      -1    19.10    0.11    0.09       0    18.96    0.11    0.09       0
        4096           128     float     sum      -1    38.13    0.11    0.09       0    38.09    0.11    0.09       0
        8192           256     float     sum      -1    39.05    0.21    0.18       0    38.71    0.21    0.19       0
       16384           512     float     sum      -1    40.07    0.41    0.36       0    39.68    0.41    0.36       0
       32768          1024     float     sum      -1    40.47    0.81    0.71       0    40.34    0.81    0.71       0
       65536          2048     float     sum      -1    47.28    1.39    1.21       0    47.73    1.37    1.20       0
      131072          4096     float     sum      -1    47.68    2.75    2.41       0    47.40    2.77    2.42       0
      262144          8192     float     sum      -1    49.99    5.24    4.59       0    49.82    5.26    4.60       0
      524288         16384     float     sum      -1    67.90    7.72    6.76       0    69.40    7.56    6.61       0
     1048576         32768     float     sum      -1   106.01    9.89    8.65       0   105.47    9.94    8.70       0
     2097152         65536     float     sum      -1   144.52   14.51   12.70       0   144.63   14.50   12.69       0
     4194304        131072     float     sum      -1   246.79   17.00   14.87       0   249.63   16.80   14.70       0
     8388608        262144     float     sum      -1   426.74   19.66   17.20       0   427.58   19.62   17.17       0
    16777216        524288     float     sum      -1   804.76   20.85   18.24       0   804.11   20.86   18.26       0
    33554432       1048576     float     sum      -1  1536.67   21.84   19.11       0  1537.26   21.83   19.10       0
    67108864       2097152     float     sum      -1  3068.14   21.87   19.14       0  3067.02   21.88   19.15       0
   134217728       4194304     float     sum      -1  6126.88   21.91   19.17       0  6130.27   21.89   19.16       0
   268435456       8388608     float     sum      -1  12229.5   21.95   19.21       0  12230.7   21.95   19.20       0
   536870912      16777216     float     sum      -1  24427.5   21.98   19.23       0  24436.0   21.97   19.22       0
  1073741824      33554432     float     sum      -1  48825.9   21.99   19.24       0  48824.5   21.99   19.24       0
  2147483648      67108864     float     sum      -1  97627.7   22.00   19.25       0  97601.8   22.00   19.25       0
# Out of bounds values : 0 OK
# Avg bus bandwidth    : 7.66734 
#
# Collective test concluded: reduce_scatter_perf
```

### 模型性能测试

#### 测试标准

[请至钉钉文档查看「电子表格」](https://alidocs.dingtalk.com/i/nodes/qnYMoO1rWxrkmoj2I0w5vgj9J47Z3je9?corpId=dingd8e1123006514592&editNotify=true&iframeQuery=anchorId%3DX02mj8rbsss2tdxxdlgsi6&utm_medium=im_card&utm_scene=person_space&utm_source=im)

对比卡型：RTX PRO 5000、RTX PRO 6000、RTX5090、RTX4090-48G、L20、MLU580-X6、MLU590-M9DK

#### 测试数据

##### 文本生成

测试模型：Qwen3-8B、Qwen3-30、Qwen3-32B

![image.png](https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/res/3BMqYybKeY5RGqwZ/img/b29fc83e-32a1-461e-952f-041f493ca702.png)

详细数据

![image.png](https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/res/3BMqYybKeY5RGqwZ/img/3bcdcbb0-1382-4416-95c0-9a7ec6c6d27d.png)

![image.png](https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/res/3BMqYybKeY5RGqwZ/img/ab0b5582-e48c-4738-a4aa-35302b552780.png)

![image.png](https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/res/3BMqYybKeY5RGqwZ/img/7809fda6-5aae-4b38-9172-2045769ce68c.png)

![image.png](https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/res/3BMqYybKeY5RGqwZ/img/1de4e22d-582b-4eee-b33a-37751b857f3f.png)

##### 文生图

测试模型：SDXL

![image.png](https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/res/3BMqYybKeY5RGqwZ/img/1c3254a6-7e2c-40b5-990b-c9295f277ed4.png)

详细数据

![image.png](https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/res/3BMqYybKeY5RGqwZ/img/7194a000-d349-428c-9382-1d2c4c9faf40.png)

##### 多模态

测试模型：Qwen2.5-VL-72B

![image.png](https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/res/3BMqYybKeY5RGqwZ/img/166604de-6611-4316-88cf-3db927f68895.png)

注意：L20性能较差，是因为测试机是双上行拓扑，互联性能较差，多卡场景下L20性能较差。

![image.png](https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/res/3BMqYybKeY5RGqwZ/img/f3d9d927-4909-4e41-b4d4-da4d870ba10e.png)

测试报表参考：[http://sinian-aiperf.alibaba-inc.com/aiperf/visualization?tab=report&reportTab=me&reportId=87](http://sinian-aiperf.alibaba-inc.com/aiperf/visualization?tab=report&reportTab=me&reportId=87)

##### 文生视频

测试模型：Wan2.2-T2V-A14B

[请至钉钉文档查看「电子表格」](https://alidocs.dingtalk.com/i/nodes/qnYMoO1rWxrkmoj2I0w5vgj9J47Z3je9?corpId=dingd8e1123006514592&editNotify=true&iframeQuery=anchorId%3DX02mj7cs20qftf313yurj&utm_medium=im_card&utm_scene=person_space&utm_source=im)

详细数据：

[请至钉钉文档查看「电子表格」](https://alidocs.dingtalk.com/i/nodes/qnYMoO1rWxrkmoj2I0w5vgj9J47Z3je9?corpId=dingd8e1123006514592&editNotify=true&iframeQuery=anchorId%3DX02mj7ci4t1v738vs7um6&utm_medium=im_card&utm_scene=person_space&utm_source=im)

# 集团搜推广性能测试

#### 测试机配置：

|  | 详细配置 |
| --- | --- |
| CPU | AMD EPYC 9A75 64-Core Processor \* 2 |
| 内存 | 96GB \* 24 |
| 硬盘 | 480GB SataSSD + NVMe |
| 网卡 | NA |
| GPU | RTX PRO 5000-48G / RTX PRO 5000-72G \* 8 |
| PCIe拓扑 | 四上行 |

#### 系统拓扑：

![image](https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/a/pgZGPA9qvUbmXoql/4840033cc4d1479fb62c026157feb85c0521.png)

参考：[https://aliyuque.antfin.com/abe/eduqzt/hrwagycwfbi6eduv?singleDoc#](https://aliyuque.antfin.com/abe/eduqzt/hrwagycwfbi6eduv?singleDoc#)

*   搜推：
    
    *   搜推应用本次一共测试了四个模型包含主搜CTR hiformer模型、主搜CTR mlp模型、主搜CTR 5TA模型、首猜CTR 模型。以l20为基线，以各个模型在**开启mps下的极限吞吐**为基准，对比4090-48G、5090、PRO5000卡型性能：**主搜CTR三个模型中PRO5000相比于l20性能提升明显20%～60%，基于transformer模型的主搜CTR hiformer模型性能提升最高有60%，但首猜CTR模型在PRO5000下性能提升较低只有10%左右。**
        
    *   **PRO5000-48G和PRO5000-72G性能基本一致。**虽然功耗从300w上升到350w，对于搜推的bench，功耗大概达到200w左右，显存占用十几个G，因此性能基本无差异。
        
*   广告：广告应用本次一共测试了展示粗排、展示精排、展示召回、搜索ctr、搜索cvr五个模型，广告的搜索ctr和搜索cvr在blackwell的5090和PRO5000上跑会core掉，需要和广告同学进一步排查原因，暂时以l20为基准比较展示粗排、展示精排、展示召回三个模型在各个卡型上的吞吐性能：**广告各模型在PRO5000上相对于l20的性能提升整体差异不大在10%～20%之间。**
    
*   RTX PRO 5000-72G vs RTX PRO 5000-48G
    
    *   大部分模型打不到功耗上限，显存使用不超过32G，两个卡上性能差异不大，但个别模型（例如广告展示召回）可以打到功耗上限，在PRO5000-72G卡型上相比PRO5000-48G卡型性能提高约6%。
        

| 场景 | 模型 | l20 | 4090-48G | PPU610E | 5090 | PRO5000-48G |
| --- | --- | --- | --- | --- | --- | --- |
| 搜推场景 | 主搜CTR mlp | 1 | 1.25 | 0.74 | 1.44 | **1.20** |
|  | 主搜CTR 5TA | 1 | 1.17 | 0.86 | 1.54 | **1.19** |
|  | 主搜CTR hiformer | 1 | 1.32 | 0.82 | 1.89 | **1.60** |
|  | 首猜CTR | 1 | 1.24 | 1.09 | 1.24 | **1.10** |
| 广告场景 | 展示粗排 | 1 | 1.59 | 0.86 | 1.47 | **1.16** |
|  | 展示精排 | 1 | 1.12 |  | 1.38 | **1.12** |
|  | 展示召回 | 1 | 1.34 |  | 1.70 | **1.19** |
|  | 搜索ctr | 1 | 1.05 |  | – | **–** |
|  | 搜索cvr | 1 | 1.71 |  | – | **–** |

![image.png](https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/res/3BMqYybKeY5RGqwZ/img/a3b9bf05-8d8a-451e-a59f-d8f688c8ebda.png)