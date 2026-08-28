# AMD MI355X 性能测试报告

### 测试结论：

*   **基础性能**
    
    *   算力
        
        *   实测sustained Gemm性能，FP16精度下，355X性能为B300的97.2%；BF16精度下，355X性能为B300的100.4%；FP8精度下，355X性能为B300的102.4%；考虑测试波动，FP16/BF16/FP8精度下的性能两者基本持平；FP4精度下，355X 性能为B300的94.9%，其中B300的FP4实测sustained GEMM性能偏低，存在优化空间；
            
        *   算力效率分析：355X FP16 sustained GEMM效率为50%（spec算力2517，实测1268），BF16为56%（spec算力2517，实测1398），FP8为54%（spec算力5033，实测2740），FP4为57%（spec算力10066，实测5784）；整体效率不高，具有提升空间；
            
    *   显存
        
        *   355X和B300的标称值为8T/s，AMD MI355X 实测显存带宽平均为B300的93.6%；355X deliver的显存效率为76%，B300为80%，355X效率比B300稍低；
            
    *   PCIE&P2P带宽
        
        *   H2D和D2H的性能355X和B300一致，可以达到56GB/s+，符合PCIE5.0的标准；
            
        *   P2P带宽：MI355X为full-mesh拓扑，无Switch，两卡间理论带宽为76.8 GB/s，4卡间为230.4GB/s，8卡间理论带宽537.6GB/s，相对B300 nvswitch 全互联的拓扑（2/4/8卡间理论带宽均为900GB/s），在多卡通信bond的场景，有较大的劣势；
            
    *   NCCL性能
        
        *   8卡下Mi355X All reduce性能为B300的48.9%，All to All 性能为B300的53.6%；4卡下All reduce性能为B300的24.9%，All to All 性能为B300的24.0%；
            
*   **模型性能**
    
    *   文生视频模型（Wan2.2-T2V-A14B）（P0优先级）
        
        *   在Paifuser框架下，在8卡场景下，Mi355X测试最优性能为B300的**94.0%**，4卡场景下Mi355X为B300的**86.7%**，2卡场景下Mi355X为B300的**75.2%**；B300目前数据为基于FA4（Flash attention 4），355X 数据基于AMD优化的aiter attn；
            
    *   文本生成模型：
        
        *   3个P1优先级模型：
            
            *   Qwen3-235B：
                
                *   FP8精度：Qwen3-235B模型，MI355X(Tp4+Ep4)性能为B300（TP4）的 **108%**；FP4精度： Qwen3-235B模型，MI355X(Tp2+Ep2)性能为B300（TP2）的 **86%**；FP4下B300性能高的原因为B300的FP4算力相对Mi355X有优势；
                    
            *   deepseek-R1：
                
                *   FP8精度：TP8，deepseek- R1 模型，MI355X性能为B300的 **76%**；FP4精度：deepseek- R1 模型，MI355X性能为B300的 **96.2%**；Deppseek- R1上，VLLM下Mi355X的性能偏低，AMD在VLLM上没有针对性的优化，在atom上优化的比较好，性能会有提升；AMD正在推动Atom合入VLLM；
                    
            *   Qwen3-next-80B：
                
                *   FP8精度：TP1，MI355X性能为B300的 **106%**；FP4精度：TP1，MI355X性能为B300的 **89.6%**；FP4下B300性能高的原因为B300的FP4算力相对Mi355X有优势；
                    
        *   文本生成小模型（Qwen3-30B、Qwen3-32B、Qwen3-8B）：
            
            *   在Qwen3-30B/32B/8B 3个小模型上，355X和B300单卡均可以放下，355X平均性能为B300的**96.3%**；
                
    *   文生图模型（SDXL）
        
        *   文生图场景，SDXL模型，FP16精度下，355X的性能为B300的82.75%；AMD最新的镜像做了group norm的优化，性能比例提升到了**89%；**
            
    *   多模态模型（Qwen2.5-VL-72B）
        
        *   多模态场景，qwen2.5\_72B\_VL模型，最新355X的性能为B300的**96.7**%；
            

### 一、Spec对比

[请至钉钉文档查看「电子表格」](https://alidocs.dingtalk.com/document/preview?chInfo=im&cid=584642421:636385791&dentryKey=jWma0DqlUQWAvvVA&docKey=4j6OJ5jXzXZARq3p&dontjump=true&iframeQuery=anchorId%3DX02mkq87aciod2sxxrk85&type=d&utm_medium=im_card&utm_source=im)

### 二、基础性能测试：

*   P2P bandwidth
    
    | P2P bandwidth（GB/s） | MI355X | B300 | MI355X/B300 |
    | --- | --- | --- | --- |
    | 单向 | 61.3 | 765.5 | 8.0% |
    | 双向 | 122.58 | 1521.53 | 8.1% |
    
    *   MI355X为full-mesh拓扑，无Switch，两卡间带宽只有76.8 GB/s，相对B300 nvswitch 全互联的拓扑有较大的劣势；
        

| MI355X XGMI （full-mesh） | B300 NVSwitch 全互联 |
| --- | --- |
| ![image.png](https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/res/mPdnpEbJ901rGqw9/img/8346b0ba-e15b-46a7-9c50-c3e1a3a7f856.png) | ![image.png](https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/res/4j6OJ5jXzXZARq3p/img/5375e1b7-c5f5-45e0-a65f-43af67dbdca5.png) |

**GPU互联带宽理论数据对比：**

|  | MI355X XGMI （full-mesh）（GB/s） | B300 NVSwitch（GB/s） | MI355X/B300 |
| --- | --- | --- | --- |
| TP8 | 7\*76.8=537.6 | 900 | 59.7% |
| TP4 | 3\*76.8=230.4 | 900 | 25.6% |
| TP2 | 1\*76.8=76.8 | 900 | 8.5% |

*   NCCL
    

|  | n | MI355X | B300 | MI355X/B300 |
| --- | --- | --- | --- | --- |
| All reduce | 2 | 59.13 | 635.2 | 9.3% |
|  | 4 | 170.53 | 686.03 | 24.9% |
|  | 8 | 407.13 | 833.4 | 48.9% |
| All to All | 2 | 59.24 | 448.81 | 13.2% |
|  | 4 | 162.52 | 675.83 | 24.0% |
|  | 8 | 362.22 | 675.2 | 53.6% |

*   PCIE bandwidth
    
    | PCIE Bandwidth | MI355X | B300 | MI355X/B300 |
    | --- | --- | --- | --- |
    | Host to Device Bandwidth（GB/s) | 56.5 | 55.67 | 101.5% |
    | Device to Host Bandwidth（GB/s) | 57.4 | 57.32 | 100.1% |
    
*   Peak gemm
    
    | Peak gemm | FP16 | BF16 | FP4 | FP8 | FP32 | INT8 | TF32 |
    | --- | --- | --- | --- | --- | --- | --- | --- |
    | MI355X | 1367 | 1795 | 6658 | 3757 | 154 | 3577 | 531 |
    | B300<br>（NV 工具） | 2309 | 2309 | 13854 | 4618 | 77 | / | 1155 |
    
*   Sustained gemm
    
    | Sustained<br>gemm | FP16 | BF16 | FP4 | FP8 | FP32 | INT8 |
    | --- | --- | --- | --- | --- | --- | --- |
    | MI355X | 1268 | 1398 | 5784 | 2740 | 153 | 3487 |
    | B300 | 1304 | 1392 | 6095 | 2676 | 70 | 148 |
    | MI355X/B300 | 0.972 | 1.004 | 0.949 | 1.024 | 2.186 | 23.561 |
    
    :::
    上述测试sustained GEMM使用的MNK size 提取的是Qwen3 model的典型size；
    
    AMD 355X 使用的为MXFP4，B300 使用的是NVFP4；
    
    B300 sustained GEMM FP4的性能测试偏低，B300 Spec FP4 性能是FP8的3倍，但是实测sustained 只有2倍，存在调优的空间；
    :::
    
*   HBM bandwidth
    

| Memory bandwidth | MI355X | B300 | MI355X/B300 |
| --- | --- | --- | --- |
| read | 7153.17495 | / | / |
| write | 5975.49247 | 7436.33 | 80.4% |
| copy | 5692.33804 | 6124.63 | 92.9% |
| mul | 6018.98312 | 5126.17 | 117.4% |
| add | 5837.62233 | 6575.52 | 88.8% |
| triad | 5831.94891 | 6587.55 | 88.5% |

:::
355X目前在write 上偏低，原因是受限于clock频率（308X 开了PTL后访存带宽有提升）；

B300 read 测试性能异常，分析为：（1）B300 FP64性能阉割了，read刚好卡到了计算受限 （2）测试方法和nv实现存在差异， nv compute占用更少而mem占用更多，测的性能会高（由double改为float并优化各个kernel的配置）；Profiling见：[https://aliyuque.antfin.com/shna0d/fhh6qi/uylhlwmdttbud5rb](https://aliyuque.antfin.com/shna0d/fhh6qi/uylhlwmdttbud5rb)
:::

### 三、Top4 模型测试

#### （1）wan 2.2

*   在Paifuser框架下，在8卡场景下，Mi355X测试最优性能为B300的**94.0%**，4卡场景下Mi355X为B300的**86.7%**，2卡场景下Mi355X为B300的**75.2%**；B300目前数据为基于FA4（Flash attention 4），355X 数据基于AMD优化的aiter attn；
    

![image.png](https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/res/4j6OJ5jXzXZARq3p/img/275589f3-229f-4529-80a7-89da61fcc471.png)

:::
百炼业务目前运行Wan模型主要是用8卡，生成的速度快，用户体验更好；

B300目前测试最好数据为FA4（Blackwell 最优性能是FA4），355X最优性能为aiter attn；

355X 由于其Full mesh拓扑，使用TP8的效率最高，详细分析：[《MI355X + WAN2.2 RCCL性能分析》](https://alidocs.dingtalk.com/i/nodes/0eMKjyp813bR4Y3QF9yb2dOKVxAZB1Gv?utm_source=dingdoc_doc&utm_medium=dingdoc_doc_plugin_card&utm_scene=person_space)

Wan详细测试参数和配置见：[《AMD MI355X性能评测》](https://alidocs.dingtalk.com/i/nodes/YndMj49yWjlAYoxjt2wDn6EOJ3pmz5aA)；
:::
:::
MFU对比分析：

从MFU的对比数据来看，355X性能为B300的85%～95% 之间较为合理，实测数据符合预期；

![image.png](https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/res/4j6OJ5jXzXZARq3p/img/b2329af9-cc97-4b92-afa1-129115f1f31b.png)
:::

*   附：Opensource和xDIT的数据对比：
    
    *   Opensource：在8卡场景下，Mi355X性能为B300的104.3%，4卡场景下Mi355X为B300的102.5%，2卡场景下Mi355X为B300的93.6%；
        

![image.png](https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/res/4j6OJ5jXzXZARq3p/img/212188e4-4eea-4b00-9abb-af437e868704.png)

*   xDIT：在8卡场景下，Mi355X性能为B300的87.1%，4卡场景下Mi355X为B300的79.4%，2卡场景下Mi355X为B300的65.7%；
    

![image.png](https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/res/4j6OJ5jXzXZARq3p/img/38ced70d-3fc9-4a05-ac7a-a5f757fe632b.png)

#### （2）Qwen3-235B

*   FP8精度：Qwen3-235B模型，MI355X（TP4+EP4）性能为B300（TP4）的 **108%**；FP4精度：使用，Qwen3-235B模型，MI355X（TP2+EP2）性能为B300（TP2）的 **86%**；FP4下B300性能高的原因为B300的FP4算力相对Mi355X有优势；
    

![image.png](https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/res/4j6OJ5jXzXZARq3p/img/c16cfcbb-0141-4652-ab56-0b1d2188e838.png)

![image.png](https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/res/4j6OJ5jXzXZARq3p/img/9157490f-389d-4155-9ade-0154f3c4a27e.png)

#### （3）deepseek- R1

*   FP8精度：使用TP8，deepseek- R1 模型，MI355X性能为B300的 **76%**；FP4精度：deepseek- R1 模型，MI355X性能为B300的 **96.2%**；
    

![image.png](https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/res/4j6OJ5jXzXZARq3p/img/0b2a4bfc-ffff-4508-b527-8fefb705dd79.png)

![image.png](https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/res/4j6OJ5jXzXZARq3p/img/05e22c49-d5cb-4953-852b-43a50587050e.png)

:::
Deppseek- R1上，VLLM下Mi355X的性能偏低，AMD在VLLM上没有针对性的优化，在atom上优化的比较好，性能会有提升；AMD正在推动Atom合入VLLM；
:::

#### （4）Qwen3-next-80B

*   FP8精度：使用TP1，MI355X性能为B300的 **106%**；FP4精度：使用TP1，MI355X性能为B300的 **89.6%；**FP4下B300性能高的原因为B300的FP4算力相对Mi355X有优势；
    

![image.png](https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/res/4j6OJ5jXzXZARq3p/img/25d7ef38-c6a6-43d6-85c9-413c553d0aaa.png)

![image.png](https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/res/4j6OJ5jXzXZARq3p/img/4bb88c94-71a5-4cfd-ad9a-183bb34b8660.png)

### 四、文本生成小模型

*   FP8精度下，在Qwen3-30B、Qwen3-32B、Qwen3-8B 3个小模型上，355X和B300单卡均可以放下，355X平均性能为B300的**96.3%**；使用AMD最新的blockscale gemm算子，qwen3 32B的性能有一定提升（73%->90%）;
    

![image.png](https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/res/4j6OJ5jXzXZARq3p/img/ea068835-6733-41c6-b961-5353d3e054f8.png)

:::
355X Qwen32B性能提升的原因是使用了刚开发的blockscale gemm. generic improvement, this is new CK tile kernel that enable 8-warp block-scaled GEMM pipeline on MI350, large M shapes ~50% uplift, small shapes also have improvement but not so big. 所有模型的FP8应该都会有收益

上述文本生成的测试数据均为非PD分离的方式，PD分离的测试镜像还未ready；
:::
:::
AMD 的FP4量化方案，以Qwen3-235B为例：

Weight quantization: OCP MXFP4, Static

Activation quantization: OCP MXFP4, Dynamic

exclude layer（除了这些层，其他的linear都量化了）： lm\_head \*mlp.gate
:::

### 五、文生图

*   文生图场景，SDXL模型，FP16精度下，355X的性能为B300的**82.75%**；AMD最新的镜像做了group norm的优化，性能比例提升到了**89%**；
    

![image.png](https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/res/4j6OJ5jXzXZARq3p/img/3cb4165e-ed5f-4d30-b545-ec50149926be.png)

### 六、多模态

*   多模态场景，qwen2.5\_72B\_VL模型，最新355X的性能为B300的**96.7**%；
    

![image.png](https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/res/4j6OJ5jXzXZARq3p/img/de2e916e-c0a5-4358-a052-e7e05a9635fd.png)

:::
AMD针对Qwen2.5 优化较少，主要集中在Qwen3 + sglang（308X on UC业务）在做针对性的优化；
:::

#### 附：完整测试数据：

[请至钉钉文档查看附件《355X&B300 对比（POC）》](https://alidocs.dingtalk.com/document/preview?chInfo=im&cid=584642421:636385791&dentryKey=jWma0DqlUQWAvvVA&docKey=4j6OJ5jXzXZARq3p&dontjump=true&iframeQuery=anchorId%3DX02ml9e3g7yz6lzlbtlm3&type=d&utm_medium=im_card&utm_source=im)