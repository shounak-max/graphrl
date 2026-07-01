

IFAC PapersOnLine 53-2 (2020) 2634–2641
ScienceDirect
Available online at www.sciencedirect.com
2405-8963 Copyright © 2020 The Authors. This is an open access article under the CC BY-NC-ND license.
Peer review under responsibility of International Federation of Automatic Control.
## 10.1016/j.ifacol.2020.12.378
## 10.1016/j.ifacol.2020.12.378
## 2405-8963
## Copyright ©
2020 The Authors. This is an open access article under the CC BY-NC-ND license

## (
http://creativecommons.org/licenses/by-nc-nd/4.0
## )
Resource Allocation in Large-Scale Wireless
Control Systems with Graph Neural Networks
## 
## Vinicius Lima
## ∗
## Mark Eisen
## ∗∗
## Konstatinos Gatsis
## ∗∗∗
## Alejandro Ribeiro
## ∗
## ∗
Electrical and Systems Engineering, University of Pennsylvania
Philadelphia, PA 19104 USA (e-mail: {vlima, aribeiro}@seas.upenn.edu).
## ∗∗
Intel Corporation, Hillsboro, OR 80523 USA (e-mail:
mark.eisen@intel.com).
## ∗∗∗
Department of Engineering Science, University of Oxford, Parks Road,
Oxford, OX1 3PJ, UK (e-mail: konstantinos.gatsis@eng.ox.ac.uk).
Abstract:Modern control systems routinely employ wireless networks to exchange information be-
tween a large number of plants, actuators and sensors. While wireless networks are defined by random,
rapidly changing conditions that challenge common control design assumptions, properly allocating
communication resources helps to maintain operation reliable. Designing resource allocation policies is
usually challenging and requires explicit knowledge of the system and communication dynamics, but
recent works have successfully explored deep reinforcement learning techniques to find optimal model-
free resource allocation policies. Deep reinforcement learning algorithms do not necessarily scale well,
however, which limits the immediate generalization of those approaches to large-scale wireless control
systems. In this paper we discuss the use of reinforcement learning and graph neural networks (GNNs) to
design model-free, scalable resource allocation policies. On the one hand, GNNs generalize the spatial-
temporal convolutions present in convolutional neural networks (CNNs) to data defined over arbitrary
graphs. In doing so, GNNs manage to exploit local regular structure encoded in graphs to reduce the
dimensionality of the learning space. The architecture of the wireless network, on the other, defines an
underlying communication graph that can be used as basis for a GNN model. Numerical experiments
show the learned policies outperform baseline resource allocation solutions.
Keywords: Resource Allocation; Control over networks; Graph Neural Networks; Reinforcement
## Learning Control; Neural Networks
## 1. INTRODUCTION
Modern control systems often use wireless communication net-
works to exchange information between plants, sensors and ac-
tuators. Wireless networks add flexibility to the control system,
but also make the design of control and communication policies
more challenging (Hespanha et al.,2007;Park et al.,2018).
Wireless networks are characterized by rapidly changing, ran-
dom communication conditions known as fading. The reliabil-
ity of the communication loop depends not only on the fading
state of the communication channel but also on the resources
assigned to that particular channel. Communication resources
are usually limited, however, and it is natural to look for an
optimal way to distribute the resources available in the network.
Mathematically, such resource allocation problems involve op-
timizing some performance metric over an allocation function,
which usually results in an infinite dimensional problem, cf.
e.g. (Cao and Li,2001;Eryilmaz and Srikant,2007). The for-
mulation of the resource allocation problem resembles that of a
statistical learning problem, allowing one to leverage machine
learning techniques for resource allocation (Eisen et al.,2019;
Liang et al.,2018). In the case of wireless control systems, we
need to balance metrics such as power consumption, latency
and reliability while assuring proper operation of the control
## 
Supported by Intel Science and Technology Center for Wireless Autonomous
Systems and ARL DCIST CRA W9111NF-17-2-0181.
plants. That is precisely the problem works on resource alloca-
tion and scheduling tackle, cf. e.g. (Rehbinder and Sanfridson,
2004;Shi et al.,2011;Gatsis et al.,2015;Charalambous et al.,
## 2017).
The dynamic nature of the problem points to reinforcement
learning as a possible framework to solve it. Reinforcement
learning aims to represent the notion that learning occurs in
interaction with the environment and its structure is particularly
suitable for problems where explicit information about underly-
ing models is limited. The association of reinforcement learning
with deep neural networks, in particular, recently led to im-
pressive results in applications such as AlphaGO (Silver et al.,
2016). Those results in turn motivated the use of similar deep
reinforcement learning techniques in other areas, among them
resource allocation for wireless control systems, cf. (Demirel
et al.,2018;Leong et al.,2018;Baumann et al.,2018) and our
previous work (Lima et al.,2020).
Deep reinforcement learning algorithms, however, usually suf-
fer from sample complexity. As the dimensionality of the prob-
lem grows, so do the number of parameters to be learned and
the number of samples necessary to train the algorithm. The
dimensionality of the learning space, however, can be reduced if
we are able to exploit some symmetry or particular structure of
the problem. In wireless networks and wireless control systems,
we can turn to the underlying communication graph to param-
Resource Allocation in Large-Scale Wireless
Control Systems with Graph Neural Networks
## 
## Vinicius Lima
## ∗
## Mark Eisen
## ∗∗
## Konstatinos Gatsis
## ∗∗∗
## Alejandro Ribeiro
## ∗
## ∗
Electrical and Systems Engineering, University of Pennsylvania
Philadelphia, PA 19104 USA (e-mail: {vlima, aribeiro}@seas.upenn.edu).
## ∗∗
Intel Corporation, Hillsboro, OR 80523 USA (e-mail:
mark.eisen@intel.com).
## ∗∗∗
Department of Engineering Science, University of Oxford, Parks Road,
Oxford, OX1 3PJ, UK (e-mail: konstantinos.gatsis@eng.ox.ac.uk).
Abstract:Modern control systems routinely employ wireless networks to exchange information be-
tween a large number of plants, actuators and sensors. While wireless networks are defined by random,
rapidly changing conditions that challenge common control design assumptions, properly allocating
communication resources helps to maintain operation reliable. Designing resource allocation policies is
usually challenging and requires explicit knowledge of the system and communication dynamics, but
recent works have successfully explored deep reinforcement learning techniques to find optimal model-
free resource allocation policies. Deep reinforcement learning algorithms do not necessarily scale well,
however, which limits the immediate generalization of those approaches to large-scale wireless control
systems. In this paper we discuss the use of reinforcement learning and graph neural networks (GNNs) to
design model-free, scalable resource allocation policies. On the one hand, GNNs generalize the spatial-
temporal convolutions present in convolutional neural networks (CNNs) to data defined over arbitrary
graphs. In doing so, GNNs manage to exploit local regular structure encoded in graphs to reduce the
dimensionality of the learning space. The architecture of the wireless network, on the other, defines an
underlying communication graph that can be used as basis for a GNN model. Numerical experiments
show the learned policies outperform baseline resource allocation solutions.
Keywords: Resource Allocation; Control over networks; Graph Neural Networks; Reinforcement
## Learning Control; Neural Networks
## 1. INTRODUCTION
Modern control systems often use wireless communication net-
works to exchange information between plants, sensors and ac-
tuators. Wireless networks add flexibility to the control system,
but also make the design of control and communication policies
more challenging (Hespanha et al.,2007;Park et al.,2018).
Wireless networks are characterized by rapidly changing, ran-
dom communication conditions known as fading. The reliabil-
ity of the communication loop depends not only on the fading
state of the communication channel but also on the resources
assigned to that particular channel. Communication resources
are usually limited, however, and it is natural to look for an
optimal way to distribute the resources available in the network.
Mathematically, such resource allocation problems involve op-
timizing some performance metric over an allocation function,
which usually results in an infinite dimensional problem, cf.
e.g. (Cao and Li,2001;Eryilmaz and Srikant,2007). The for-
mulation of the resource allocation problem resembles that of a
statistical learning problem, allowing one to leverage machine
learning techniques for resource allocation (Eisen et al.,2019;
Liang et al.,2018). In the case of wireless control systems, we
need to balance metrics such as power consumption, latency
and reliability while assuring proper operation of the control
## 
Supported by Intel Science and Technology Center for Wireless Autonomous
Systems and ARL DCIST CRA W9111NF-17-2-0181.
plants. That is precisely the problem works on resource alloca-
tion and scheduling tackle, cf. e.g. (Rehbinder and Sanfridson,
2004;Shi et al.,2011;Gatsis et al.,2015;Charalambous et al.,
## 2017).
The dynamic nature of the problem points to reinforcement
learning as a possible framework to solve it. Reinforcement
learning aims to represent the notion that learning occurs in
interaction with the environment and its structure is particularly
suitable for problems where explicit information about underly-
ing models is limited. The association of reinforcement learning
with deep neural networks, in particular, recently led to im-
pressive results in applications such as AlphaGO (Silver et al.,
2016). Those results in turn motivated the use of similar deep
reinforcement learning techniques in other areas, among them
resource allocation for wireless control systems, cf. (Demirel
et al.,2018;Leong et al.,2018;Baumann et al.,2018) and our
previous work (Lima et al.,2020).
Deep reinforcement learning algorithms, however, usually suf-
fer from sample complexity. As the dimensionality of the prob-
lem grows, so do the number of parameters to be learned and
the number of samples necessary to train the algorithm. The
dimensionality of the learning space, however, can be reduced if
we are able to exploit some symmetry or particular structure of
the problem. In wireless networks and wireless control systems,
we can turn to the underlying communication graph to param-
Resource Allocation in Large-Scale Wireless
Control Systems with Graph Neural Networks
## 
## Vinicius Lima
## ∗
## Mark Eisen
## ∗∗
## Konstatinos Gatsis
## ∗∗∗
## Alejandro Ribeiro
## ∗
## ∗
Electrical and Systems Engineering, University of Pennsylvania
Philadelphia, PA 19104 USA (e-mail: {vlima, aribeiro}@seas.upenn.edu).
## ∗∗
Intel Corporation, Hillsboro, OR 80523 USA (e-mail:
mark.eisen@intel.com).
## ∗∗∗
Department of Engineering Science, University of Oxford, Parks Road,
Oxford, OX1 3PJ, UK (e-mail: konstantinos.gatsis@eng.ox.ac.uk).
Abstract:Modern control systems routinely employ wireless networks to exchange information be-
tween a large number of plants, actuators and sensors. While wireless networks are defined by random,
rapidly changing conditions that challenge common control design assumptions, properly allocating
communication resources helps to maintain operation reliable. Designing resource allocation policies is
usually challenging and requires explicit knowledge of the system and communication dynamics, but
recent works have successfully explored deep reinforcement learning techniques to find optimal model-
free resource allocation policies. Deep reinforcement learning algorithms do not necessarily scale well,
however, which limits the immediate generalization of those approaches to large-scale wireless control
systems. In this paper we discuss the use of reinforcement learning and graph neural networks (GNNs) to
design model-free, scalable resource allocation policies. On the one hand, GNNs generalize the spatial-
temporal convolutions present in convolutional neural networks (CNNs) to data defined over arbitrary
graphs. In doing so, GNNs manage to exploit local regular structure encoded in graphs to reduce the
dimensionality of the learning space. The architecture of the wireless network, on the other, defines an
underlying communication graph that can be used as basis for a GNN model. Numerical experiments
show the learned policies outperform baseline resource allocation solutions.
Keywords: Resource Allocation; Control over networks; Graph Neural Networks; Reinforcement
## Learning Control; Neural Networks
## 1. INTRODUCTION
Modern control systems often use wireless communication net-
works to exchange information between plants, sensors and ac-
tuators. Wireless networks add flexibility to the control system,
but also make the design of control and communication policies
more challenging (Hespanha et al.,2007;Park et al.,2018).
Wireless networks are characterized by rapidly changing, ran-
dom communication conditions known as fading. The reliabil-
ity of the communication loop depends not only on the fading
state of the communication channel but also on the resources
assigned to that particular channel. Communication resources
are usually limited, however, and it is natural to look for an
optimal way to distribute the resources available in the network.
Mathematically, such resource allocation problems involve op-
timizing some performance metric over an allocation function,
which usually results in an infinite dimensional problem, cf.
e.g. (Cao and Li,2001;Eryilmaz and Srikant,2007). The for-
mulation of the resource allocation problem resembles that of a
statistical learning problem, allowing one to leverage machine
learning techniques for resource allocation (Eisen et al.,2019;
Liang et al.,2018). In the case of wireless control systems, we
need to balance metrics such as power consumption, latency
and reliability while assuring proper operation of the control
## 
Supported by Intel Science and Technology Center for Wireless Autonomous
Systems and ARL DCIST CRA W9111NF-17-2-0181.
plants. That is precisely the problem works on resource alloca-
tion and scheduling tackle, cf. e.g. (Rehbinder and Sanfridson,
2004;Shi et al.,2011;Gatsis et al.,2015;Charalambous et al.,
## 2017).
The dynamic nature of the problem points to reinforcement
learning as a possible framework to solve it. Reinforcement
learning aims to represent the notion that learning occurs in
interaction with the environment and its structure is particularly
suitable for problems where explicit information about underly-
ing models is limited. The association of reinforcement learning
with deep neural networks, in particular, recently led to im-
pressive results in applications such as AlphaGO (Silver et al.,
2016). Those results in turn motivated the use of similar deep
reinforcement learning techniques in other areas, among them
resource allocation for wireless control systems, cf. (Demirel
et al.,2018;Leong et al.,2018;Baumann et al.,2018) and our
previous work (Lima et al.,2020).
Deep reinforcement learning algorithms, however, usually suf-
fer from sample complexity. As the dimensionality of the prob-
lem grows, so do the number of parameters to be learned and
the number of samples necessary to train the algorithm. The
dimensionality of the learning space, however, can be reduced if
we are able to exploit some symmetry or particular structure of
the problem. In wireless networks and wireless control systems,
we can turn to the underlying communication graph to param-
Resource Allocation in Large-Scale Wireless
Control Systems with Graph Neural Networks
## 
## Vinicius Lima
## ∗
## Mark Eisen
## ∗∗
## Konstatinos Gatsis
## ∗∗∗
## Alejandro Ribeiro
## ∗
## ∗
Electrical and Systems Engineering, University of Pennsylvania
Philadelphia, PA 19104 USA (e-mail: {vlima, aribeiro}@seas.upenn.edu).
## ∗∗
Intel Corporation, Hillsboro, OR 80523 USA (e-mail:
mark.eisen@intel.com).
## ∗∗∗
Department of Engineering Science, University of Oxford, Parks Road,
Oxford, OX1 3PJ, UK (e-mail: konstantinos.gatsis@eng.ox.ac.uk).
Abstract:Modern control systems routinely employ wireless networks to exchange information be-
tween a large number of plants, actuators and sensors. While wireless networks are defined by random,
rapidly changing conditions that challenge common control design assumptions, properly allocating
communication resources helps to maintain operation reliable. Designing resource allocation policies is
usually challenging and requires explicit knowledge of the system and communication dynamics, but
recent works have successfully explored deep reinforcement learning techniques to find optimal model-
free resource allocation policies. Deep reinforcement learning algorithms do not necessarily scale well,
however, which limits the immediate generalization of those approaches to large-scale wireless control
systems. In this paper we discuss the use of reinforcement learning and graph neural networks (GNNs) to
design model-free, scalable resource allocation policies. On the one hand, GNNs generalize the spatial-
temporal convolutions present in convolutional neural networks (CNNs) to data defined over arbitrary
graphs. In doing so, GNNs manage to exploit local regular structure encoded in graphs to reduce the
dimensionality of the learning space. The architecture of the wireless network, on the other, defines an
underlying communication graph that can be used as basis for a GNN model. Numerical experiments
show the learned policies outperform baseline resource allocation solutions.
Keywords: Resource Allocation; Control over networks; Graph Neural Networks; Reinforcement
## Learning Control; Neural Networks
## 1. INTRODUCTION
Modern control systems often use wireless communication net-
works to exchange information between plants, sensors and ac-
tuators. Wireless networks add flexibility to the control system,
but also make the design of control and communication policies
more challenging (Hespanha et al.,2007;Park et al.,2018).
Wireless networks are characterized by rapidly changing, ran-
dom communication conditions known as fading. The reliabil-
ity of the communication loop depends not only on the fading
state of the communication channel but also on the resources
assigned to that particular channel. Communication resources
are usually limited, however, and it is natural to look for an
optimal way to distribute the resources available in the network.
Mathematically, such resource allocation problems involve op-
timizing some performance metric over an allocation function,
which usually results in an infinite dimensional problem, cf.
e.g. (Cao and Li,2001;Eryilmaz and Srikant,2007). The for-
mulation of the resource allocation problem resembles that of a
statistical learning problem, allowing one to leverage machine
learning techniques for resource allocation (Eisen et al.,2019;
Liang et al.,2018). In the case of wireless control systems, we
need to balance metrics such as power consumption, latency
and reliability while assuring proper operation of the control
## 
Supported by Intel Science and Technology Center for Wireless Autonomous
Systems and ARL DCIST CRA W9111NF-17-2-0181.
plants. That is precisely the problem works on resource alloca-
tion and scheduling tackle, cf. e.g. (Rehbinder and Sanfridson,
2004;Shi et al.,2011;Gatsis et al.,2015;Charalambous et al.,
## 2017).
The dynamic nature of the problem points to reinforcement
learning as a possible framework to solve it. Reinforcement
learning aims to represent the notion that learning occurs in
interaction with the environment and its structure is particularly
suitable for problems where explicit information about underly-
ing models is limited. The association of reinforcement learning
with deep neural networks, in particular, recently led to im-
pressive results in applications such as AlphaGO (Silver et al.,
2016). Those results in turn motivated the use of similar deep
reinforcement learning techniques in other areas, among them
resource allocation for wireless control systems, cf. (Demirel
et al.,2018;Leong et al.,2018;Baumann et al.,2018) and our
previous work (Lima et al.,2020).
Deep reinforcement learning algorithms, however, usually suf-
fer from sample complexity. As the dimensionality of the prob-
lem grows, so do the number of parameters to be learned and
the number of samples necessary to train the algorithm. The
dimensionality of the learning space, however, can be reduced if
we are able to exploit some symmetry or particular structure of
the problem. In wireless networks and wireless control systems,
we can turn to the underlying communication graph to param-
Resource Allocation in Large-Scale Wireless
Control Systems with Graph Neural Networks
## 
## Vinicius Lima
## ∗
## Mark Eisen
## ∗∗
## Konstatinos Gatsis
## ∗∗∗
## Alejandro Ribeiro
## ∗
## ∗
Electrical and Systems Engineering, University of Pennsylvania
Philadelphia, PA 19104 USA (e-mail: {vlima, aribeiro}@seas.upenn.edu).
## ∗∗
Intel Corporation, Hillsboro, OR 80523 USA (e-mail:
mark.eisen@intel.com).
## ∗∗∗
Department of Engineering Science, University of Oxford, Parks Road,
Oxford, OX1 3PJ, UK (e-mail: konstantinos.gatsis@eng.ox.ac.uk).
Abstract:Modern control systems routinely employ wireless networks to exchange information be-
tween a large number of plants, actuators and sensors. While wireless networks are defined by random,
rapidly changing conditions that challenge common control design assumptions, properly allocating
communication resources helps to maintain operation reliable. Designing resource allocation policies is
usually challenging and requires explicit knowledge of the system and communication dynamics, but
recent works have successfully explored deep reinforcement learning techniques to find optimal model-
free resource allocation policies. Deep reinforcement learning algorithms do not necessarily scale well,
however, which limits the immediate generalization of those approaches to large-scale wireless control
systems. In this paper we discuss the use of reinforcement learning and graph neural networks (GNNs) to
design model-free, scalable resource allocation policies. On the one hand, GNNs generalize the spatial-
temporal convolutions present in convolutional neural networks (CNNs) to data defined over arbitrary
graphs. In doing so, GNNs manage to exploit local regular structure encoded in graphs to reduce the
dimensionality of the learning space. The architecture of the wireless network, on the other, defines an
underlying communication graph that can be used as basis for a GNN model. Numerical experiments
show the learned policies outperform baseline resource allocation solutions.
Keywords: Resource Allocation; Control over networks; Graph Neural Networks; Reinforcement
## Learning Control; Neural Networks
## 1. INTRODUCTION
Modern control systems often use wireless communication net-
works to exchange information between plants, sensors and ac-
tuators. Wireless networks add flexibility to the control system,
but also make the design of control and communication policies
more challenging (Hespanha et al.,2007;Park et al.,2018).
Wireless networks are characterized by rapidly changing, ran-
dom communication conditions known as fading. The reliabil-
ity of the communication loop depends not only on the fading
state of the communication channel but also on the resources
assigned to that particular channel. Communication resources
are usually limited, however, and it is natural to look for an
optimal way to distribute the resources available in the network.
Mathematically, such resource allocation problems involve op-
timizing some performance metric over an allocation function,
which usually results in an infinite dimensional problem, cf.
e.g. (Cao and Li,2001;Eryilmaz and Srikant,2007). The for-
mulation of the resource allocation problem resembles that of a
statistical learning problem, allowing one to leverage machine
learning techniques for resource allocation (Eisen et al.,2019;
Liang et al.,2018). In the case of wireless control systems, we
need to balance metrics such as power consumption, latency
and reliability while assuring proper operation of the control
## 
Supported by Intel Science and Technology Center for Wireless Autonomous
Systems and ARL DCIST CRA W9111NF-17-2-0181.
plants. That is precisely the problem works on resource alloca-
tion and scheduling tackle, cf. e.g. (Rehbinder and Sanfridson,
2004;Shi et al.,2011;Gatsis et al.,2015;Charalambous et al.,
## 2017).
The dynamic nature of the problem points to reinforcement
learning as a possible framework to solve it. Reinforcement
learning aims to represent the notion that learning occurs in
interaction with the environment and its structure is particularly
suitable for problems where explicit information about underly-
ing models is limited. The association of reinforcement learning
with deep neural networks, in particular, recently led to im-
pressive results in applications such as AlphaGO (Silver et al.,
2016). Those results in turn motivated the use of similar deep
reinforcement learning techniques in other areas, among them
resource allocation for wireless control systems, cf. (Demirel
et al.,2018;Leong et al.,2018;Baumann et al.,2018) and our
previous work (Lima et al.,2020).
Deep reinforcement learning algorithms, however, usually suf-
fer from sample complexity. As the dimensionality of the prob-
lem grows, so do the number of parameters to be learned and
the number of samples necessary to train the algorithm. The
dimensionality of the learning space, however, can be reduced if
we are able to exploit some symmetry or particular structure of
the problem. In wireless networks and wireless control systems,
we can turn to the underlying communication graph to param-
Resource Allocation in Large-Scale Wireless
Control Systems with Graph Neural Networks
## 
## Vinicius Lima
## ∗
## Mark Eisen
## ∗∗
## Konstatinos Gatsis
## ∗∗∗
## Alejandro Ribeiro
## ∗
## ∗
Electrical and Systems Engineering, University of Pennsylvania
Philadelphia, PA 19104 USA (e-mail: {vlima, aribeiro}@seas.upenn.edu).
## ∗∗
Intel Corporation, Hillsboro, OR 80523 USA (e-mail:
mark.eisen@intel.com).
## ∗∗∗
Department of Engineering Science, University of Oxford, Parks Road,
Oxford, OX1 3PJ, UK (e-mail: konstantinos.gatsis@eng.ox.ac.uk).
Abstract:Modern control systems routinely employ wireless networks to exchange information be-
tween a large number of plants, actuators and sensors. While wireless networks are defined by random,
rapidly changing conditions that challenge common control design assumptions, properly allocating
communication resources helps to maintain operation reliable. Designing resource allocation policies is
usually challenging and requires explicit knowledge of the system and communication dynamics, but
recent works have successfully explored deep reinforcement learning techniques to find optimal model-
free resource allocation policies. Deep reinforcement learning algorithms do not necessarily scale well,
however, which limits the immediate generalization of those approaches to large-scale wireless control
systems. In this paper we discuss the use of reinforcement learning and graph neural networks (GNNs) to
design model-free, scalable resource allocation policies. On the one hand, GNNs generalize the spatial-
temporal convolutions present in convolutional neural networks (CNNs) to data defined over arbitrary
graphs. In doing so, GNNs manage to exploit local regular structure encoded in graphs to reduce the
dimensionality of the learning space. The architecture of the wireless network, on the other, defines an
underlying communication graph that can be used as basis for a GNN model. Numerical experiments
show the learned policies outperform baseline resource allocation solutions.
Keywords: Resource Allocation; Control over networks; Graph Neural Networks; Reinforcement
## Learning Control; Neural Networks
## 1. INTRODUCTION
Modern control systems often use wireless communication net-
works to exchange information between plants, sensors and ac-
tuators. Wireless networks add flexibility to the control system,
but also make the design of control and communication policies
more challenging (Hespanha et al.,2007;Park et al.,2018).
Wireless networks are characterized by rapidly changing, ran-
dom communication conditions known as fading. The reliabil-
ity of the communication loop depends not only on the fading
state of the communication channel but also on the resources
assigned to that particular channel. Communication resources
are usually limited, however, and it is natural to look for an
optimal way to distribute the resources available in the network.
Mathematically, such resource allocation problems involve op-
timizing some performance metric over an allocation function,
which usually results in an infinite dimensional problem, cf.
e.g. (Cao and Li,2001;Eryilmaz and Srikant,2007). The for-
mulation of the resource allocation problem resembles that of a
statistical learning problem, allowing one to leverage machine
learning techniques for resource allocation (Eisen et al.,2019;
Liang et al.,2018). In the case of wireless control systems, we
need to balance metrics such as power consumption, latency
and reliability while assuring proper operation of the control
## 
Supported by Intel Science and Technology Center for Wireless Autonomous
Systems and ARL DCIST CRA W9111NF-17-2-0181.
plants. That is precisely the problem works on resource alloca-
tion and scheduling tackle, cf. e.g. (Rehbinder and Sanfridson,
2004;Shi et al.,2011;Gatsis et al.,2015;Charalambous et al.,
## 2017).
The dynamic nature of the problem points to reinforcement
learning as a possible framework to solve it. Reinforcement
learning aims to represent the notion that learning occurs in
interaction with the environment and its structure is particularly
suitable for problems where explicit information about underly-
ing models is limited. The association of reinforcement learning
with deep neural networks, in particular, recently led to im-
pressive results in applications such as AlphaGO (Silver et al.,
2016). Those results in turn motivated the use of similar deep
reinforcement learning techniques in other areas, among them
resource allocation for wireless control systems, cf. (Demirel
et al.,2018;Leong et al.,2018;Baumann et al.,2018) and our
previous work (Lima et al.,2020).
Deep reinforcement learning algorithms, however, usually suf-
fer from sample complexity. As the dimensionality of the prob-
lem grows, so do the number of parameters to be learned and
the number of samples necessary to train the algorithm. The
dimensionality of the learning space, however, can be reduced if
we are able to exploit some symmetry or particular structure of
the problem. In wireless networks and wireless control systems,
we can turn to the underlying communication graph to param-
Resource Allocation in Large-Scale Wireless
Control Systems with Graph Neural Networks
## 
## Vinicius Lima
## ∗
## Mark Eisen
## ∗∗
## Konstatinos Gatsis
## ∗∗∗
## Alejandro Ribeiro
## ∗
## ∗
Electrical and Systems Engineering, University of Pennsylvania
Philadelphia, PA 19104 USA (e-mail: {vlima, aribeiro}@seas.upenn.edu).
## ∗∗
Intel Corporation, Hillsboro, OR 80523 USA (e-mail:
mark.eisen@intel.com).
## ∗∗∗
Department of Engineering Science, University of Oxford, Parks Road,
Oxford, OX1 3PJ, UK (e-mail: konstantinos.gatsis@eng.ox.ac.uk).
Abstract:Modern control systems routinely employ wireless networks to exchange information be-
tween a large number of plants, actuators and sensors. While wireless networks are defined by random,
rapidly changing conditions that challenge common control design assumptions, properly allocating
communication resources helps to maintain operation reliable. Designing resource allocation policies is
usually challenging and requires explicit knowledge of the system and communication dynamics, but
recent works have successfully explored deep reinforcement learning techniques to find optimal model-
free resource allocation policies. Deep reinforcement learning algorithms do not necessarily scale well,
however, which limits the immediate generalization of those approaches to large-scale wireless control
systems. In this paper we discuss the use of reinforcement learning and graph neural networks (GNNs) to
design model-free, scalable resource allocation policies. On the one hand, GNNs generalize the spatial-
temporal convolutions present in convolutional neural networks (CNNs) to data defined over arbitrary
graphs. In doing so, GNNs manage to exploit local regular structure encoded in graphs to reduce the
dimensionality of the learning space. The architecture of the wireless network, on the other, defines an
underlying communication graph that can be used as basis for a GNN model. Numerical experiments
show the learned policies outperform baseline resource allocation solutions.
Keywords: Resource Allocation; Control over networks; Graph Neural Networks; Reinforcement
## Learning Control; Neural Networks
## 1. INTRODUCTION
Modern control systems often use wireless communication net-
works to exchange information between plants, sensors and ac-
tuators. Wireless networks add flexibility to the control system,
but also make the design of control and communication policies
more challenging (Hespanha et al.,2007;Park et al.,2018).
Wireless networks are characterized by rapidly changing, ran-
dom communication conditions known as fading. The reliabil-
ity of the communication loop depends not only on the fading
state of the communication channel but also on the resources
assigned to that particular channel. Communication resources
are usually limited, however, and it is natural to look for an
optimal way to distribute the resources available in the network.
Mathematically, such resource allocation problems involve op-
timizing some performance metric over an allocation function,
which usually results in an infinite dimensional problem, cf.
e.g. (Cao and Li,2001;Eryilmaz and Srikant,2007). The for-
mulation of the resource allocation problem resembles that of a
statistical learning problem, allowing one to leverage machine
learning techniques for resource allocation (Eisen et al.,2019;
Liang et al.,2018). In the case of wireless control systems, we
need to balance metrics such as power consumption, latency
and reliability while assuring proper operation of the control
## 
Supported by Intel Science and Technology Center for Wireless Autonomous
Systems and ARL DCIST CRA W9111NF-17-2-0181.
plants. That is precisely the problem works on resource alloca-
tion and scheduling tackle, cf. e.g. (Rehbinder and Sanfridson,
2004;Shi et al.,2011;Gatsis et al.,2015;Charalambous et al.,
## 2017).
The dynamic nature of the problem points to reinforcement
learning as a possible framework to solve it. Reinforcement
learning aims to represent the notion that learning occurs in
interaction with the environment and its structure is particularly
suitable for problems where explicit information about underly-
ing models is limited. The association of reinforcement learning
with deep neural networks, in particular, recently led to im-
pressive results in applications such as AlphaGO (Silver et al.,
2016). Those results in turn motivated the use of similar deep
reinforcement learning techniques in other areas, among them
resource allocation for wireless control systems, cf. (Demirel
et al.,2018;Leong et al.,2018;Baumann et al.,2018) and our
previous work (Lima et al.,2020).
Deep reinforcement learning algorithms, however, usually suf-
fer from sample complexity. As the dimensionality of the prob-
lem grows, so do the number of parameters to be learned and
the number of samples necessary to train the algorithm. The
dimensionality of the learning space, however, can be reduced if
we are able to exploit some symmetry or particular structure of
the problem. In wireless networks and wireless control systems,
we can turn to the underlying communication graph to param-
Resource Allocation in Large-Scale Wireless
Control Systems with Graph Neural Networks
## 
## Vinicius Lima
## ∗
## Mark Eisen
## ∗∗
## Konstatinos Gatsis
## ∗∗∗
## Alejandro Ribeiro
## ∗
## ∗
Electrical and Systems Engineering, University of Pennsylvania
Philadelphia, PA 19104 USA (e-mail: {vlima, aribeiro}@seas.upenn.edu).
## ∗∗
Intel Corporation, Hillsboro, OR 80523 USA (e-mail:
mark.eisen@intel.com).
## ∗∗∗
Department of Engineering Science, University of Oxford, Parks Road,
Oxford, OX1 3PJ, UK (e-mail: konstantinos.gatsis@eng.ox.ac.uk).
Abstract:Modern control systems routinely employ wireless networks to exchange information be-
tween a large number of plants, actuators and sensors. While wireless networks are defined by random,
rapidly changing conditions that challenge common control design assumptions, properly allocating
communication resources helps to maintain operation reliable. Designing resource allocation policies is
usually challenging and requires explicit knowledge of the system and communication dynamics, but
recent works have successfully explored deep reinforcement learning techniques to find optimal model-
free resource allocation policies. Deep reinforcement learning algorithms do not necessarily scale well,
however, which limits the immediate generalization of those approaches to large-scale wireless control
systems. In this paper we discuss the use of reinforcement learning and graph neural networks (GNNs) to
design model-free, scalable resource allocation policies. On the one hand, GNNs generalize the spatial-
temporal convolutions present in convolutional neural networks (CNNs) to data defined over arbitrary
graphs. In doing so, GNNs manage to exploit local regular structure encoded in graphs to reduce the
dimensionality of the learning space. The architecture of the wireless network, on the other, defines an
underlying communication graph that can be used as basis for a GNN model. Numerical experiments
show the learned policies outperform baseline resource allocation solutions.
Keywords: Resource Allocation; Control over networks; Graph Neural Networks; Reinforcement
## Learning Control; Neural Networks
## 1. INTRODUCTION
Modern control systems often use wireless communication net-
works to exchange information between plants, sensors and ac-
tuators. Wireless networks add flexibility to the control system,
but also make the design of control and communication policies
more challenging (Hespanha et al.,2007;Park et al.,2018).
Wireless networks are characterized by rapidly changing, ran-
dom communication conditions known as fading. The reliabil-
ity of the communication loop depends not only on the fading
state of the communication channel but also on the resources
assigned to that particular channel. Communication resources
are usually limited, however, and it is natural to look for an
optimal way to distribute the resources available in the network.
Mathematically, such resource allocation problems involve op-
timizing some performance metric over an allocation function,
which usually results in an infinite dimensional problem, cf.
e.g. (Cao and Li,2001;Eryilmaz and Srikant,2007). The for-
mulation of the resource allocation problem resembles that of a
statistical learning problem, allowing one to leverage machine
learning techniques for resource allocation (Eisen et al.,2019;
Liang et al.,2018). In the case of wireless control systems, we
need to balance metrics such as power consumption, latency
and reliability while assuring proper operation of the control
## 
Supported by Intel Science and Technology Center for Wireless Autonomous
Systems and ARL DCIST CRA W9111NF-17-2-0181.
plants. That is precisely the problem works on resource alloca-
tion and scheduling tackle, cf. e.g. (Rehbinder and Sanfridson,
2004;Shi et al.,2011;Gatsis et al.,2015;Charalambous et al.,
## 2017).
The dynamic nature of the problem points to reinforcement
learning as a possible framework to solve it. Reinforcement
learning aims to represent the notion that learning occurs in
interaction with the environment and its structure is particularly
suitable for problems where explicit information about underly-
ing models is limited. The association of reinforcement learning
with deep neural networks, in particular, recently led to im-
pressive results in applications such as AlphaGO (Silver et al.,
2016). Those results in turn motivated the use of similar deep
reinforcement learning techniques in other areas, among them
resource allocation for wireless control systems, cf. (Demirel
et al.,2018;Leong et al.,2018;Baumann et al.,2018) and our
previous work (Lima et al.,2020).
Deep reinforcement learning algorithms, however, usually suf-
fer from sample complexity. As the dimensionality of the prob-
lem grows, so do the number of parameters to be learned and
the number of samples necessary to train the algorithm. The
dimensionality of the learning space, however, can be reduced if
we are able to exploit some symmetry or particular structure of
the problem. In wireless networks and wireless control systems,
we can turn to the underlying communication graph to param-

Vinicius Lima  et al. / IFAC PapersOnLine 53-2 (2020) 2634–2641 2635
## Copyright ©
2020 The Authors. This is an open access article under the CC BY-NC-ND license

## (
http://creativecommons.org/licenses/by-nc-nd/4.0
## )
Resource Allocation in Large-Scale Wireless
Control Systems with Graph Neural Networks
## 
## Vinicius Lima
## ∗
## Mark Eisen
## ∗∗
## Konstatinos Gatsis
## ∗∗∗
## Alejandro Ribeiro
## ∗
## ∗
Electrical and Systems Engineering, University of Pennsylvania
Philadelphia, PA 19104 USA (e-mail: {vlima, aribeiro}@seas.upenn.edu).
## ∗∗
Intel Corporation, Hillsboro, OR 80523 USA (e-mail:
mark.eisen@intel.com).
## ∗∗∗
Department of Engineering Science, University of Oxford, Parks Road,
Oxford, OX1 3PJ, UK (e-mail: konstantinos.gatsis@eng.ox.ac.uk).
Abstract:Modern control systems routinely employ wireless networks to exchange information be-
tween a large number of plants, actuators and sensors. While wireless networks are defined by random,
rapidly changing conditions that challenge common control design assumptions, properly allocating
communication resources helps to maintain operation reliable. Designing resource allocation policies is
usually challenging and requires explicit knowledge of the system and communication dynamics, but
recent works have successfully explored deep reinforcement learning techniques to find optimal model-
free resource allocation policies. Deep reinforcement learning algorithms do not necessarily scale well,
however, which limits the immediate generalization of those approaches to large-scale wireless control
systems. In this paper we discuss the use of reinforcement learning and graph neural networks (GNNs) to
design model-free, scalable resource allocation policies. On the one hand, GNNs generalize the spatial-
temporal convolutions present in convolutional neural networks (CNNs) to data defined over arbitrary
graphs. In doing so, GNNs manage to exploit local regular structure encoded in graphs to reduce the
dimensionality of the learning space. The architecture of the wireless network, on the other, defines an
underlying communication graph that can be used as basis for a GNN model. Numerical experiments
show the learned policies outperform baseline resource allocation solutions.
Keywords: Resource Allocation; Control over networks; Graph Neural Networks; Reinforcement
## Learning Control; Neural Networks
## 1. INTRODUCTION
Modern control systems often use wireless communication net-
works to exchange information between plants, sensors and ac-
tuators. Wireless networks add flexibility to the control system,
but also make the design of control and communication policies
more challenging (Hespanha et al.,2007;Park et al.,2018).
Wireless networks are characterized by rapidly changing, ran-
dom communication conditions known as fading. The reliabil-
ity of the communication loop depends not only on the fading
state of the communication channel but also on the resources
assigned to that particular channel. Communication resources
are usually limited, however, and it is natural to look for an
optimal way to distribute the resources available in the network.
Mathematically, such resource allocation problems involve op-
timizing some performance metric over an allocation function,
which usually results in an infinite dimensional problem, cf.
e.g. (Cao and Li,2001;Eryilmaz and Srikant,2007). The for-
mulation of the resource allocation problem resembles that of a
statistical learning problem, allowing one to leverage machine
learning techniques for resource allocation (Eisen et al.,2019;
Liang et al.,2018). In the case of wireless control systems, we
need to balance metrics such as power consumption, latency
and reliability while assuring proper operation of the control
## 
Supported by Intel Science and Technology Center for Wireless Autonomous
Systems and ARL DCIST CRA W9111NF-17-2-0181.
plants. That is precisely the problem works on resource alloca-
tion and scheduling tackle, cf. e.g. (Rehbinder and Sanfridson,
2004;Shi et al.,2011;Gatsis et al.,2015;Charalambous et al.,
## 2017).
The dynamic nature of the problem points to reinforcement
learning as a possible framework to solve it. Reinforcement
learning aims to represent the notion that learning occurs in
interaction with the environment and its structure is particularly
suitable for problems where explicit information about underly-
ing models is limited. The association of reinforcement learning
with deep neural networks, in particular, recently led to im-
pressive results in applications such as AlphaGO (Silver et al.,
2016). Those results in turn motivated the use of similar deep
reinforcement learning techniques in other areas, among them
resource allocation for wireless control systems, cf. (Demirel
et al.,2018;Leong et al.,2018;Baumann et al.,2018) and our
previous work (Lima et al.,2020).
Deep reinforcement learning algorithms, however, usually suf-
fer from sample complexity. As the dimensionality of the prob-
lem grows, so do the number of parameters to be learned and
the number of samples necessary to train the algorithm. The
dimensionality of the learning space, however, can be reduced if
we are able to exploit some symmetry or particular structure of
the problem. In wireless networks and wireless control systems,
we can turn to the underlying communication graph to param-
Resource Allocation in Large-Scale Wireless
Control Systems with Graph Neural Networks
## 
## Vinicius Lima
## ∗
## Mark Eisen
## ∗∗
## Konstatinos Gatsis
## ∗∗∗
## Alejandro Ribeiro
## ∗
## ∗
Electrical and Systems Engineering, University of Pennsylvania
Philadelphia, PA 19104 USA (e-mail: {vlima, aribeiro}@seas.upenn.edu).
## ∗∗
Intel Corporation, Hillsboro, OR 80523 USA (e-mail:
mark.eisen@intel.com).
## ∗∗∗
Department of Engineering Science, University of Oxford, Parks Road,
Oxford, OX1 3PJ, UK (e-mail: konstantinos.gatsis@eng.ox.ac.uk).
Abstract:Modern control systems routinely employ wireless networks to exchange information be-
tween a large number of plants, actuators and sensors. While wireless networks are defined by random,
rapidly changing conditions that challenge common control design assumptions, properly allocating
communication resources helps to maintain operation reliable. Designing resource allocation policies is
usually challenging and requires explicit knowledge of the system and communication dynamics, but
recent works have successfully explored deep reinforcement learning techniques to find optimal model-
free resource allocation policies. Deep reinforcement learning algorithms do not necessarily scale well,
however, which limits the immediate generalization of those approaches to large-scale wireless control
systems. In this paper we discuss the use of reinforcement learning and graph neural networks (GNNs) to
design model-free, scalable resource allocation policies. On the one hand, GNNs generalize the spatial-
temporal convolutions present in convolutional neural networks (CNNs) to data defined over arbitrary
graphs. In doing so, GNNs manage to exploit local regular structure encoded in graphs to reduce the
dimensionality of the learning space. The architecture of the wireless network, on the other, defines an
underlying communication graph that can be used as basis for a GNN model. Numerical experiments
show the learned policies outperform baseline resource allocation solutions.
Keywords: Resource Allocation; Control over networks; Graph Neural Networks; Reinforcement
## Learning Control; Neural Networks
## 1. INTRODUCTION
Modern control systems often use wireless communication net-
works to exchange information between plants, sensors and ac-
tuators. Wireless networks add flexibility to the control system,
but also make the design of control and communication policies
more challenging (Hespanha et al.,2007;Park et al.,2018).
Wireless networks are characterized by rapidly changing, ran-
dom communication conditions known as fading. The reliabil-
ity of the communication loop depends not only on the fading
state of the communication channel but also on the resources
assigned to that particular channel. Communication resources
are usually limited, however, and it is natural to look for an
optimal way to distribute the resources available in the network.
Mathematically, such resource allocation problems involve op-
timizing some performance metric over an allocation function,
which usually results in an infinite dimensional problem, cf.
e.g. (Cao and Li,2001;Eryilmaz and Srikant,2007). The for-
mulation of the resource allocation problem resembles that of a
statistical learning problem, allowing one to leverage machine
learning techniques for resource allocation (Eisen et al.,2019;
Liang et al.,2018). In the case of wireless control systems, we
need to balance metrics such as power consumption, latency
and reliability while assuring proper operation of the control
## 
Supported by Intel Science and Technology Center for Wireless Autonomous
Systems and ARL DCIST CRA W9111NF-17-2-0181.
plants. That is precisely the problem works on resource alloca-
tion and scheduling tackle, cf. e.g. (Rehbinder and Sanfridson,
2004;Shi et al.,2011;Gatsis et al.,2015;Charalambous et al.,
## 2017).
The dynamic nature of the problem points to reinforcement
learning as a possible framework to solve it. Reinforcement
learning aims to represent the notion that learning occurs in
interaction with the environment and its structure is particularly
suitable for problems where explicit information about underly-
ing models is limited. The association of reinforcement learning
with deep neural networks, in particular, recently led to im-
pressive results in applications such as AlphaGO (Silver et al.,
2016). Those results in turn motivated the use of similar deep
reinforcement learning techniques in other areas, among them
resource allocation for wireless control systems, cf. (Demirel
et al.,2018;Leong et al.,2018;Baumann et al.,2018) and our
previous work (Lima et al.,2020).
Deep reinforcement learning algorithms, however, usually suf-
fer from sample complexity. As the dimensionality of the prob-
lem grows, so do the number of parameters to be learned and
the number of samples necessary to train the algorithm. The
dimensionality of the learning space, however, can be reduced if
we are able to exploit some symmetry or particular structure of
the problem. In wireless networks and wireless control systems,
we can turn to the underlying communication graph to param-
Resource Allocation in Large-Scale Wireless
Control Systems with Graph Neural Networks
## 
## Vinicius Lima
## ∗
## Mark Eisen
## ∗∗
## Konstatinos Gatsis
## ∗∗∗
## Alejandro Ribeiro
## ∗
## ∗
Electrical and Systems Engineering, University of Pennsylvania
Philadelphia, PA 19104 USA (e-mail: {vlima, aribeiro}@seas.upenn.edu).
## ∗∗
Intel Corporation, Hillsboro, OR 80523 USA (e-mail:
mark.eisen@intel.com).
## ∗∗∗
Department of Engineering Science, University of Oxford, Parks Road,
Oxford, OX1 3PJ, UK (e-mail: konstantinos.gatsis@eng.ox.ac.uk).
Abstract:Modern control systems routinely employ wireless networks to exchange information be-
tween a large number of plants, actuators and sensors. While wireless networks are defined by random,
rapidly changing conditions that challenge common control design assumptions, properly allocating
communication resources helps to maintain operation reliable. Designing resource allocation policies is
usually challenging and requires explicit knowledge of the system and communication dynamics, but
recent works have successfully explored deep reinforcement learning techniques to find optimal model-
free resource allocation policies. Deep reinforcement learning algorithms do not necessarily scale well,
however, which limits the immediate generalization of those approaches to large-scale wireless control
systems. In this paper we discuss the use of reinforcement learning and graph neural networks (GNNs) to
design model-free, scalable resource allocation policies. On the one hand, GNNs generalize the spatial-
temporal convolutions present in convolutional neural networks (CNNs) to data defined over arbitrary
graphs. In doing so, GNNs manage to exploit local regular structure encoded in graphs to reduce the
dimensionality of the learning space. The architecture of the wireless network, on the other, defines an
underlying communication graph that can be used as basis for a GNN model. Numerical experiments
show the learned policies outperform baseline resource allocation solutions.
Keywords: Resource Allocation; Control over networks; Graph Neural Networks; Reinforcement
## Learning Control; Neural Networks
## 1. INTRODUCTION
Modern control systems often use wireless communication net-
works to exchange information between plants, sensors and ac-
tuators. Wireless networks add flexibility to the control system,
but also make the design of control and communication policies
more challenging (Hespanha et al.,2007;Park et al.,2018).
Wireless networks are characterized by rapidly changing, ran-
dom communication conditions known as fading. The reliabil-
ity of the communication loop depends not only on the fading
state of the communication channel but also on the resources
assigned to that particular channel. Communication resources
are usually limited, however, and it is natural to look for an
optimal way to distribute the resources available in the network.
Mathematically, such resource allocation problems involve op-
timizing some performance metric over an allocation function,
which usually results in an infinite dimensional problem, cf.
e.g. (Cao and Li,2001;Eryilmaz and Srikant,2007). The for-
mulation of the resource allocation problem resembles that of a
statistical learning problem, allowing one to leverage machine
learning techniques for resource allocation (Eisen et al.,2019;
Liang et al.,2018). In the case of wireless control systems, we
need to balance metrics such as power consumption, latency
and reliability while assuring proper operation of the control
## 
Supported by Intel Science and Technology Center for Wireless Autonomous
Systems and ARL DCIST CRA W9111NF-17-2-0181.
plants. That is precisely the problem works on resource alloca-
tion and scheduling tackle, cf. e.g. (Rehbinder and Sanfridson,
2004;Shi et al.,2011;Gatsis et al.,2015;Charalambous et al.,
## 2017).
The dynamic nature of the problem points to reinforcement
learning as a possible framework to solve it. Reinforcement
learning aims to represent the notion that learning occurs in
interaction with the environment and its structure is particularly
suitable for problems where explicit information about underly-
ing models is limited. The association of reinforcement learning
with deep neural networks, in particular, recently led to im-
pressive results in applications such as AlphaGO (Silver et al.,
2016). Those results in turn motivated the use of similar deep
reinforcement learning techniques in other areas, among them
resource allocation for wireless control systems, cf. (Demirel
et al.,2018;Leong et al.,2018;Baumann et al.,2018) and our
previous work (Lima et al.,2020).
Deep reinforcement learning algorithms, however, usually suf-
fer from sample complexity. As the dimensionality of the prob-
lem grows, so do the number of parameters to be learned and
the number of samples necessary to train the algorithm. The
dimensionality of the learning space, however, can be reduced if
we are able to exploit some symmetry or particular structure of
the problem. In wireless networks and wireless control systems,
we can turn to the underlying communication graph to param-
Resource Allocation in Large-Scale Wireless
Control Systems with Graph Neural Networks
## 
## Vinicius Lima
## ∗
## Mark Eisen
## ∗∗
## Konstatinos Gatsis
## ∗∗∗
## Alejandro Ribeiro
## ∗
## ∗
Electrical and Systems Engineering, University of Pennsylvania
Philadelphia, PA 19104 USA (e-mail: {vlima, aribeiro}@seas.upenn.edu).
## ∗∗
Intel Corporation, Hillsboro, OR 80523 USA (e-mail:
mark.eisen@intel.com).
## ∗∗∗
Department of Engineering Science, University of Oxford, Parks Road,
Oxford, OX1 3PJ, UK (e-mail: konstantinos.gatsis@eng.ox.ac.uk).
Abstract:Modern control systems routinely employ wireless networks to exchange information be-
tween a large number of plants, actuators and sensors. While wireless networks are defined by random,
rapidly changing conditions that challenge common control design assumptions, properly allocating
communication resources helps to maintain operation reliable. Designing resource allocation policies is
usually challenging and requires explicit knowledge of the system and communication dynamics, but
recent works have successfully explored deep reinforcement learning techniques to find optimal model-
free resource allocation policies. Deep reinforcement learning algorithms do not necessarily scale well,
however, which limits the immediate generalization of those approaches to large-scale wireless control
systems. In this paper we discuss the use of reinforcement learning and graph neural networks (GNNs) to
design model-free, scalable resource allocation policies. On the one hand, GNNs generalize the spatial-
temporal convolutions present in convolutional neural networks (CNNs) to data defined over arbitrary
graphs. In doing so, GNNs manage to exploit local regular structure encoded in graphs to reduce the
dimensionality of the learning space. The architecture of the wireless network, on the other, defines an
underlying communication graph that can be used as basis for a GNN model. Numerical experiments
show the learned policies outperform baseline resource allocation solutions.
Keywords: Resource Allocation; Control over networks; Graph Neural Networks; Reinforcement
## Learning Control; Neural Networks
## 1. INTRODUCTION
Modern control systems often use wireless communication net-
works to exchange information between plants, sensors and ac-
tuators. Wireless networks add flexibility to the control system,
but also make the design of control and communication policies
more challenging (Hespanha et al.,2007;Park et al.,2018).
Wireless networks are characterized by rapidly changing, ran-
dom communication conditions known as fading. The reliabil-
ity of the communication loop depends not only on the fading
state of the communication channel but also on the resources
assigned to that particular channel. Communication resources
are usually limited, however, and it is natural to look for an
optimal way to distribute the resources available in the network.
Mathematically, such resource allocation problems involve op-
timizing some performance metric over an allocation function,
which usually results in an infinite dimensional problem, cf.
e.g. (Cao and Li,2001;Eryilmaz and Srikant,2007). The for-
mulation of the resource allocation problem resembles that of a
statistical learning problem, allowing one to leverage machine
learning techniques for resource allocation (Eisen et al.,2019;
Liang et al.,2018). In the case of wireless control systems, we
need to balance metrics such as power consumption, latency
and reliability while assuring proper operation of the control
## 
Supported by Intel Science and Technology Center for Wireless Autonomous
Systems and ARL DCIST CRA W9111NF-17-2-0181.
plants. That is precisely the problem works on resource alloca-
tion and scheduling tackle, cf. e.g. (Rehbinder and Sanfridson,
2004;Shi et al.,2011;Gatsis et al.,2015;Charalambous et al.,
## 2017).
The dynamic nature of the problem points to reinforcement
learning as a possible framework to solve it. Reinforcement
learning aims to represent the notion that learning occurs in
interaction with the environment and its structure is particularly
suitable for problems where explicit information about underly-
ing models is limited. The association of reinforcement learning
with deep neural networks, in particular, recently led to im-
pressive results in applications such as AlphaGO (Silver et al.,
2016). Those results in turn motivated the use of similar deep
reinforcement learning techniques in other areas, among them
resource allocation for wireless control systems, cf. (Demirel
et al.,2018;Leong et al.,2018;Baumann et al.,2018) and our
previous work (Lima et al.,2020).
Deep reinforcement learning algorithms, however, usually suf-
fer from sample complexity. As the dimensionality of the prob-
lem grows, so do the number of parameters to be learned and
the number of samples necessary to train the algorithm. The
dimensionality of the learning space, however, can be reduced if
we are able to exploit some symmetry or particular structure of
the problem. In wireless networks and wireless control systems,
we can turn to the underlying communication graph to param-
Resource Allocation in Large-Scale Wireless
Control Systems with Graph Neural Networks
## 
## Vinicius Lima
## ∗
## Mark Eisen
## ∗∗
## Konstatinos Gatsis
## ∗∗∗
## Alejandro Ribeiro
## ∗
## ∗
Electrical and Systems Engineering, University of Pennsylvania
Philadelphia, PA 19104 USA (e-mail: {vlima, aribeiro}@seas.upenn.edu).
## ∗∗
Intel Corporation, Hillsboro, OR 80523 USA (e-mail:
mark.eisen@intel.com).
## ∗∗∗
Department of Engineering Science, University of Oxford, Parks Road,
Oxford, OX1 3PJ, UK (e-mail: konstantinos.gatsis@eng.ox.ac.uk).
Abstract:Modern control systems routinely employ wireless networks to exchange information be-
tween a large number of plants, actuators and sensors. While wireless networks are defined by random,
rapidly changing conditions that challenge common control design assumptions, properly allocating
communication resources helps to maintain operation reliable. Designing resource allocation policies is
usually challenging and requires explicit knowledge of the system and communication dynamics, but
recent works have successfully explored deep reinforcement learning techniques to find optimal model-
free resource allocation policies. Deep reinforcement learning algorithms do not necessarily scale well,
however, which limits the immediate generalization of those approaches to large-scale wireless control
systems. In this paper we discuss the use of reinforcement learning and graph neural networks (GNNs) to
design model-free, scalable resource allocation policies. On the one hand, GNNs generalize the spatial-
temporal convolutions present in convolutional neural networks (CNNs) to data defined over arbitrary
graphs. In doing so, GNNs manage to exploit local regular structure encoded in graphs to reduce the
dimensionality of the learning space. The architecture of the wireless network, on the other, defines an
underlying communication graph that can be used as basis for a GNN model. Numerical experiments
show the learned policies outperform baseline resource allocation solutions.
Keywords: Resource Allocation; Control over networks; Graph Neural Networks; Reinforcement
## Learning Control; Neural Networks
## 1. INTRODUCTION
Modern control systems often use wireless communication net-
works to exchange information between plants, sensors and ac-
tuators. Wireless networks add flexibility to the control system,
but also make the design of control and communication policies
more challenging (Hespanha et al.,2007;Park et al.,2018).
Wireless networks are characterized by rapidly changing, ran-
dom communication conditions known as fading. The reliabil-
ity of the communication loop depends not only on the fading
state of the communication channel but also on the resources
assigned to that particular channel. Communication resources
are usually limited, however, and it is natural to look for an
optimal way to distribute the resources available in the network.
Mathematically, such resource allocation problems involve op-
timizing some performance metric over an allocation function,
which usually results in an infinite dimensional problem, cf.
e.g. (Cao and Li,2001;Eryilmaz and Srikant,2007). The for-
mulation of the resource allocation problem resembles that of a
statistical learning problem, allowing one to leverage machine
learning techniques for resource allocation (Eisen et al.,2019;
Liang et al.,2018). In the case of wireless control systems, we
need to balance metrics such as power consumption, latency
and reliability while assuring proper operation of the control
## 
Supported by Intel Science and Technology Center for Wireless Autonomous
Systems and ARL DCIST CRA W9111NF-17-2-0181.
plants. That is precisely the problem works on resource alloca-
tion and scheduling tackle, cf. e.g. (Rehbinder and Sanfridson,
2004;Shi et al.,2011;Gatsis et al.,2015;Charalambous et al.,
## 2017).
The dynamic nature of the problem points to reinforcement
learning as a possible framework to solve it. Reinforcement
learning aims to represent the notion that learning occurs in
interaction with the environment and its structure is particularly
suitable for problems where explicit information about underly-
ing models is limited. The association of reinforcement learning
with deep neural networks, in particular, recently led to im-
pressive results in applications such as AlphaGO (Silver et al.,
2016). Those results in turn motivated the use of similar deep
reinforcement learning techniques in other areas, among them
resource allocation for wireless control systems, cf. (Demirel
et al.,2018;Leong et al.,2018;Baumann et al.,2018) and our
previous work (Lima et al.,2020).
Deep reinforcement learning algorithms, however, usually suf-
fer from sample complexity. As the dimensionality of the prob-
lem grows, so do the number of parameters to be learned and
the number of samples necessary to train the algorithm. The
dimensionality of the learning space, however, can be reduced if
we are able to exploit some symmetry or particular structure of
the problem. In wireless networks and wireless control systems,
we can turn to the underlying communication graph to param-
Resource Allocation in Large-Scale Wireless
Control Systems with Graph Neural Networks
## 
## Vinicius Lima
## ∗
## Mark Eisen
## ∗∗
## Konstatinos Gatsis
## ∗∗∗
## Alejandro Ribeiro
## ∗
## ∗
Electrical and Systems Engineering, University of Pennsylvania
Philadelphia, PA 19104 USA (e-mail: {vlima, aribeiro}@seas.upenn.edu).
## ∗∗
Intel Corporation, Hillsboro, OR 80523 USA (e-mail:
mark.eisen@intel.com).
## ∗∗∗
Department of Engineering Science, University of Oxford, Parks Road,
Oxford, OX1 3PJ, UK (e-mail: konstantinos.gatsis@eng.ox.ac.uk).
Abstract:Modern control systems routinely employ wireless networks to exchange information be-
tween a large number of plants, actuators and sensors. While wireless networks are defined by random,
rapidly changing conditions that challenge common control design assumptions, properly allocating
communication resources helps to maintain operation reliable. Designing resource allocation policies is
usually challenging and requires explicit knowledge of the system and communication dynamics, but
recent works have successfully explored deep reinforcement learning techniques to find optimal model-
free resource allocation policies. Deep reinforcement learning algorithms do not necessarily scale well,
however, which limits the immediate generalization of those approaches to large-scale wireless control
systems. In this paper we discuss the use of reinforcement learning and graph neural networks (GNNs) to
design model-free, scalable resource allocation policies. On the one hand, GNNs generalize the spatial-
temporal convolutions present in convolutional neural networks (CNNs) to data defined over arbitrary
graphs. In doing so, GNNs manage to exploit local regular structure encoded in graphs to reduce the
dimensionality of the learning space. The architecture of the wireless network, on the other, defines an
underlying communication graph that can be used as basis for a GNN model. Numerical experiments
show the learned policies outperform baseline resource allocation solutions.
Keywords: Resource Allocation; Control over networks; Graph Neural Networks; Reinforcement
## Learning Control; Neural Networks
## 1. INTRODUCTION
Modern control systems often use wireless communication net-
works to exchange information between plants, sensors and ac-
tuators. Wireless networks add flexibility to the control system,
but also make the design of control and communication policies
more challenging (Hespanha et al.,2007;Park et al.,2018).
Wireless networks are characterized by rapidly changing, ran-
dom communication conditions known as fading. The reliabil-
ity of the communication loop depends not only on the fading
state of the communication channel but also on the resources
assigned to that particular channel. Communication resources
are usually limited, however, and it is natural to look for an
optimal way to distribute the resources available in the network.
Mathematically, such resource allocation problems involve op-
timizing some performance metric over an allocation function,
which usually results in an infinite dimensional problem, cf.
e.g. (Cao and Li,2001;Eryilmaz and Srikant,2007). The for-
mulation of the resource allocation problem resembles that of a
statistical learning problem, allowing one to leverage machine
learning techniques for resource allocation (Eisen et al.,2019;
Liang et al.,2018). In the case of wireless control systems, we
need to balance metrics such as power consumption, latency
and reliability while assuring proper operation of the control
## 
Supported by Intel Science and Technology Center for Wireless Autonomous
Systems and ARL DCIST CRA W9111NF-17-2-0181.
plants. That is precisely the problem works on resource alloca-
tion and scheduling tackle, cf. e.g. (Rehbinder and Sanfridson,
2004;Shi et al.,2011;Gatsis et al.,2015;Charalambous et al.,
## 2017).
The dynamic nature of the problem points to reinforcement
learning as a possible framework to solve it. Reinforcement
learning aims to represent the notion that learning occurs in
interaction with the environment and its structure is particularly
suitable for problems where explicit information about underly-
ing models is limited. The association of reinforcement learning
with deep neural networks, in particular, recently led to im-
pressive results in applications such as AlphaGO (Silver et al.,
2016). Those results in turn motivated the use of similar deep
reinforcement learning techniques in other areas, among them
resource allocation for wireless control systems, cf. (Demirel
et al.,2018;Leong et al.,2018;Baumann et al.,2018) and our
previous work (Lima et al.,2020).
Deep reinforcement learning algorithms, however, usually suf-
fer from sample complexity. As the dimensionality of the prob-
lem grows, so do the number of parameters to be learned and
the number of samples necessary to train the algorithm. The
dimensionality of the learning space, however, can be reduced if
we are able to exploit some symmetry or particular structure of
the problem. In wireless networks and wireless control systems,
we can turn to the underlying communication graph to param-
eterize the allocation policy (Lee et al.,2019); in particular,
we substitute graph neural networks (GNNs) instead of tradi-
tional neural networks (Eisen and Ribeiro,2019; Shen et al.,
2019). GNNs generalize time- or spatial-domain convolutions
in traditional convolutional neural networks (CNNs) to explore
regularity in general graph structures (Scarselli et al.,2009;
Gama et al.,2019). Training in GNNs boils down to learning
the coefficients of the filters used to aggregate information from
the network nodes — instead of the weights of the linear combi-
nations at each hidden unit as in multilayer neural networks —,
thus reducing the number of overall parameters the algorithm
must learn.
Here we consider a centralized setting where independent con-
trol plants share a wireless communication medium. Allocation
decisions are taken by a remote base station (BS) based on
estimates of current plant states and channel conditions (Sec-
tion 2). The wireless communication model takes into account
fading and interference, defining a graph that allows us to
use GNNs (Section 4) to parameterize the resource allocation
policy. A standard reinforcement learning framework (Section
3) is then used to learn the coefficients (i.e. graph filters) of
the resource allocation policy. Numerical experiments (Section
5) illustrate the use of the proposed approach. Throughout the
paper uppercase letters refer to matrices and lowercase letters
to vectors. Positive (semi)definiteness of a matrix is indicated
byX(≥)>0.RandNstand for the set of real and natural
numbers.
## 2. RESOURCE ALLOCATION IN CONTROL SYSTEMS
Consider a system made up bymindependent plants sharing
a common wireless medium as exemplified in Figure 1. As is
common in large scale applications — e.g. industrial control
— the plants are organized into various cells; within each
cell the plants share a common wireless base station (BS).
We further assume each BS is configured in a multiple-input-
single-output (MISO) configuration, with dedicated transmit
antennas serving each of the plants in its cell. At each time
instant a plant samples its state and sends this information to
its base station (BS) containing a centralized controller. The
base station then sends the corresponding control signals back
to the plants with some allocated resources based on the plant
states and channel conditions. The dynamics of each planti
is given by a discrete, time-invariant but not necessarily linear
modelf(·,·):R
p
## ×R
q
## →R
p
mapping a current state vector
x
## (i)
t
## ∈R
p
and corresponding control inputu
## (i)
t
## ∈R
q
to the next
state of the system. Each of those plants is affected by some
random noisew
## (i)
t
## ∈R
p
with covariance matrixW
## (i)
## ∈R
p×p
standing for eventual disturbances and unmodeled dynamics,
x
## (i)
t+1
## =f
## (
x
## (i)
t
## ,u
## (i)
t
## )
## +w
## (i)
t
## .(1)
The control inputu
## (i)
t
is designed as some function of the state,
i.e.u
## (i)
t
## =g(x
## (i)
t
), such as a standard linear quadratic regulator
in the case of linear plants.
In this setting the plants close their feedback loop over a shared
wireless network overseen by a base station. This medium is
inherently noisy and prone to packet drops. When the plant
is able to successfully receive the control signal, the feedback
loop is closed, and the plant can execute the ensuing control
action. When the plant cannot reliably receive the signal, how-
ever, it relies on a local estimate of the current control signal.
## BS1
## BS2
plant 1
plant 2
plant 3
plantm−1
plantm
x
## (1)
u
## (1)
x
## (2)
u
## (2)
x
## (3)
u
## (3)
x
## (m−1)
u
## (m−1)
x
## (m)
u
## (m)
Fig. 1.  Wireless control system made up bymindependent
plants with statesx
## (i)
## .
Under these assumptions, the dynamics of each plant can be
represented by
x
## (i)
t+1
## =
## 
## 
## 
f
## (
x
## (i)
t
## ,u
## (i)
t
## )
## +w
## (i)
t
,closed loop,
f
## (
x
## (i)
t
## , ̃u
## (i)
t
## )
## +w
## (i)
t
,open loop,
## (2)
where ̃u
## (i)
t
is an estimate ofu
## (i)
t
computed locally at the plant,
such as the last successfully received control signal.
The probability of closing the feedback loop over the communi-
cation channel will depend on the resources or power assigned
to the plant as well as a random channel state known as wireless
fading. Let thenh
## (ii)
,i∈[m], a random variable describing
the fading state experienced between the plantiand its paired
antenna in its cell’s BS. That fading state is comprised of a
constant slow fading term dependent on the distance between
the plant and the BS, and a random fast fading term drawn
from a probability distributiono(h). Moreover, since multiple
control plants share the communication network, information
packets from a plant might interfere with those from others.
That interference is described by a random variableh
## (ji)
, which
reflects the fading state between plantj’s dedicated transmit an-
tenna and planti. These can be aggregated in a random matrix
Hdescribing the fading states and interference coefficients of
the communication model,
## H=
## 
## 
## 
h
## (11)
## ...h
## (1m)
## .
## .
## .
## .
## .
## .
## .
## .
## .
h
## (m1)
## ...h
## (mm)
## 
## 
## 
## .(3)
Now, denote byα
## (i)
## ∈R
## +
the power assigned to planti. In this
setting the signal to noise plus interference ratio for plantiwill
be given by
## SNIR
## (i)
## =
h
## (ii)
α
## (i)
## (H)
σ
## 2
## +
## ∑
j=i
h
## (ji)
α
## (j)
## (H)
## ,(4)
withσ
## 2
the variance of the communication channel noise. The
probability of the plant receiving the feedback control signal
will depend on the ratio above. Formally, define a function
v:R
## +
## ×R
## +
→[0,1]that, given a resource allocation dis-
tribution as well as fading and interference conditions, returns
the probability of successfully receiving the information packet.
We assume each control plant in the system will then close the
feedback loop with probability

2636 Vinicius Lima  et al. / IFAC PapersOnLine 53-2 (2020) 2634–2641
v(α
## (i)
,H)=1−exp
## (
## −SNIR
## (i)
## )
## .(5)
This allows us to rewrite the system dynamics in (2) as
x
## (i)
t+1
## =
## 
## 
## 
f
## (
x
## (i)
t
## ,u
## (i)
t
## )
## +w
## (i)
t
## ,w.p.v(α
## (i)
## ,H),
f
## (
x
## (i)
t
## , ̃u
## (i)
t
## )
## +w
## (i)
t
## ,w.p.1−v(α
## (i)
## ,H).
## (6)
From the structure of the control system (6) and equations (4)
- (5), we can see that allocating more power to a plant will
increase the chances of that plant closing its control loop. In
most practical systems, however, we do not have unlimited
power to allocate between the communication channels. The
resource allocation problem consists of properly allocating re-
sources available in the communication network while keeping
all plants in desirable states. We want to find a resource allo-
cation functionα(H,x)that, given current fading and interfer-
ence conditions aggregated in the interference matrixH
t
## (3)
and plant statesx
t
## :=[x
## (1)
t
## ;...;x
## (m)
t
], distributes a maximum
power budgetp
max
among the plants. It is important to keep the
plants operating around an equilibrium point, and as such we
consider a finite horizon, cumulative quadratic metric to assess
the performance of the allocation function. The constrained
resource allocation problem can then be formulated as
min
α(H,x)
## E
α(H,x)
x
## 0
## [
## T
## ∑
t=0
x
## ᵀ
t
## Q
t
x
t
## |x
## 0
## =ˆx
## 0
## ]
s.t.α(H,x)∈P;P=
## {
α(H,x):
m
## ∑
i=1
α
## (i)
## ≤p
max
## }
## ,
## (7)
withQ
t
## ≥0andα
## (i)
theith component of the resource alloca-
tion vectorα(H,x), i.e. resource allocated to planti. At each
timet, the BS uses powerα
## (i)
t
=[α(H
t
## ,x
t
## )]
i
to send the con-
trol signalu
## (i)
back to planti. The communication exchange
subsequently occurs with success rate given byv(α
## (i)
t
## ,H
t
## )(5)
and plantievolves according to (6).
In (7), the objective involves finding the resource allocation
functionα(x,h)that results in the minimum operation cost
of the plants while satisfying the resource constraints. Note
that this leads to an (infinite-dimensional) optimization prob-
lem over a functionα(x,h). It is generally intractable to find
optimal solutions even for problems with a low number of
plants and with short optimization horizons. Moreover, finding
an optimal policy directly in (7) necessarily requires explicit
knowledge of the plant dynamics and communication models
in (6), which are often unavailable in practice. The challenging
nature of the problem and the search for model-free allocation
policies motivated recent works (Demirel et al.,2018;Bau-
mann et al.,2018;Lima et al.,2020) to use deep reinforcement
learning techniques to design resource allocation functions in
wireless control systems.
## 3. REINFORCEMENT LEARNING FOR RESOURCE
## ALLOCATION
Reinforcement learning represents the idea that learning occurs
in interaction with the environment: at each time step, an
agent executes some action, observes the resulting state of the
system, receives a cost from the environment and then tries to
find actions that minimize the cumulative value of those one-
step costs (Sutton and Barto,2018). Reinforcement learning
problems are mathematically described in terms of Markov
Decision Processes (MDPs). A MDP is a tuple〈S,A,P〉with
Sa set of states,Aa set of actions andPa state transition
probability kernel. The state transition probability kernelP:
S×A×S→[0,1]assigns to each triplet(s,a,s
## ′
## )the
probability of moving from statestos
## ′
if actionais chosen.
A transition from a states
t
tos
t+1
incurs a cost per stager
t
## ,
and the agent takes actions according to a stochastic policy
π(a|s)in a spaceΠ. That policy corresponds to a probability
distribution that gives the probability of the agent to choose an
actionawhen its current state iss. The agent’s objective is to
minimize the cumulative cost
J(π,s):=E
π
s
## [R
t
## ]=E
π
s
## [
## T
## ∑
k=1
γ
t
r
k+t+1
## ]
## (8)
starting from statesand following a policyπ(·)withγ∈(0,1]
a given discount factor (Hernandez-Lerma and Lasserre,1996;
Sutton and Barto,2018;Szepesvári,2010). The optimization
problem then consists in finding a policyπ
## ∗
that achieves the
minimum of the value function
## J
## ∗
## (s)=inf
π∈Π
J(π,s),s∈S.(9)
In the resource allocation setting we consider the base station
as a centralized agent taking actions (allocation decisions) on
## R
m
## +
according to some resource allocation policyp(H,x,u).
At each time instant the base station defines the allocation
policy based on estimates of the plant states and channel and
interference conditionsH, as well as on previously used control
inputs. The state of the agent is then given by
s
t
## =[H
t
## ;x
t
## ]=
## [
## H
t
## ;x
## (1)
t
## ...;x
## (m)
t
## ;u
## (1)
t
## ...;u
## (m)
t
## ]
## .
As usual in control systems, the performance of the resource al-
location function is measured by a quadratic cost that penalizes
large deviations from the equilibrium point,
J(π,s)=E
p(h,x)
s
## [
## T
## ∑
t=0
γ
t
x
## ᵀ
t
## Q
t
x
t
## |x
## 0
## =ˆx
## 0
## ]
## .(10)
Here we will make use of policy-based reinforcement learning
algorithms, and thus the resource allocation functionα(h,x)is
first parameterized with some stochastic policyπ(p|s;θ). That
policy is fully specified by some parameter vectorθ∈R
r
, i.e.
α(h,x)=π(p|s;θ).(11)
The resource allocation problem can then be written as
min
θ
## E
π(h,x;θ)
x
## 0
## [
## T
## ∑
t=0
γ
t
x
## ᵀ
t
## Q
t
x
t
## |x
## 0
## =ˆx
## 0
## ]
π(h,x;θ)∈P;P=
## {
π(h,x;θ):
m
## ∑
i=1
π
## (i)
## ≤p
max
## }
## (12)
Note that the cost function will now depend on the parameters
θ, allowing us to take
J(θ)=E
π(h,x;θ)
x
## 0
## [
## T
## ∑
t=0
γ
t
x
## ᵀ
t
## Q
t
x
t
## |x
## 0
## =ˆx
## 0
## ]
## .(13)
To find the optimal allocation policy in this setting, at each iter-
ation we will perform approximate gradient descent in the cost
functionJ(θ)(Sutton and Barto,2018, ch. 13). The gradient
descent step is based on some estimate∇
## ˆ
## J(θ
t
)of the gradient
ofJ(θ)with respect toθ, yielding
θ
t+1
## =θ
t
## −β∇
## ˆ
## J(θ
t
## ),(14)

Vinicius Lima  et al. / IFAC PapersOnLine 53-2 (2020) 2634–2641 2637
v(α
## (i)
,H)=1−exp
## (
## −SNIR
## (i)
## )
## .(5)
This allows us to rewrite the system dynamics in (2) as
x
## (i)
t+1
## =
## 
## 
## 
f
## (
x
## (i)
t
## ,u
## (i)
t
## )
## +w
## (i)
t
## ,w.p.v(α
## (i)
## ,H),
f
## (
x
## (i)
t
## , ̃u
## (i)
t
## )
## +w
## (i)
t
## ,w.p.1−v(α
## (i)
## ,H).
## (6)
From the structure of the control system (6) and equations (4)
- (5), we can see that allocating more power to a plant will
increase the chances of that plant closing its control loop. In
most practical systems, however, we do not have unlimited
power to allocate between the communication channels. The
resource allocation problem consists of properly allocating re-
sources available in the communication network while keeping
all plants in desirable states. We want to find a resource allo-
cation functionα(H,x)that, given current fading and interfer-
ence conditions aggregated in the interference matrixH
t
## (3)
and plant statesx
t
## :=[x
## (1)
t
## ;...;x
## (m)
t
], distributes a maximum
power budgetp
max
among the plants. It is important to keep the
plants operating around an equilibrium point, and as such we
consider a finite horizon, cumulative quadratic metric to assess
the performance of the allocation function. The constrained
resource allocation problem can then be formulated as
min
α(H,x)
## E
α(H,x)
x
## 0
## [
## T
## ∑
t=0
x
## ᵀ
t
## Q
t
x
t
## |x
## 0
## =ˆx
## 0
## ]
s.t.α(H,x)∈P;P=
## {
α(H,x):
m
## ∑
i=1
α
## (i)
## ≤p
max
## }
## ,
## (7)
withQ
t
## ≥0andα
## (i)
theith component of the resource alloca-
tion vectorα(H,x), i.e. resource allocated to planti. At each
timet, the BS uses powerα
## (i)
t
=[α(H
t
## ,x
t
## )]
i
to send the con-
trol signalu
## (i)
back to planti. The communication exchange
subsequently occurs with success rate given byv(α
## (i)
t
## ,H
t
## )(5)
and plantievolves according to (6).
In (7), the objective involves finding the resource allocation
functionα(x,h)that results in the minimum operation cost
of the plants while satisfying the resource constraints. Note
that this leads to an (infinite-dimensional) optimization prob-
lem over a functionα(x,h). It is generally intractable to find
optimal solutions even for problems with a low number of
plants and with short optimization horizons. Moreover, finding
an optimal policy directly in (7) necessarily requires explicit
knowledge of the plant dynamics and communication models
in (6), which are often unavailable in practice. The challenging
nature of the problem and the search for model-free allocation
policies motivated recent works (Demirel et al.,2018;Bau-
mann et al.,2018;Lima et al.,2020) to use deep reinforcement
learning techniques to design resource allocation functions in
wireless control systems.
## 3. REINFORCEMENT LEARNING FOR RESOURCE
## ALLOCATION
Reinforcement learning represents the idea that learning occurs
in interaction with the environment: at each time step, an
agent executes some action, observes the resulting state of the
system, receives a cost from the environment and then tries to
find actions that minimize the cumulative value of those one-
step costs (Sutton and Barto,2018). Reinforcement learning
problems are mathematically described in terms of Markov
Decision Processes (MDPs). A MDP is a tuple〈S,A,P〉with
Sa set of states,Aa set of actions andPa state transition
probability kernel. The state transition probability kernelP:
S×A×S→[0,1]assigns to each triplet(s,a,s
## ′
## )the
probability of moving from statestos
## ′
if actionais chosen.
A transition from a states
t
tos
t+1
incurs a cost per stager
t
## ,
and the agent takes actions according to a stochastic policy
π(a|s)in a spaceΠ. That policy corresponds to a probability
distribution that gives the probability of the agent to choose an
actionawhen its current state iss. The agent’s objective is to
minimize the cumulative cost
J(π,s):=E
π
s
## [R
t
## ]=E
π
s
## [
## T
## ∑
k=1
γ
t
r
k+t+1
## ]
## (8)
starting from statesand following a policyπ(·)withγ∈(0,1]
a given discount factor (Hernandez-Lerma and Lasserre,1996;
Sutton and Barto,2018;Szepesvári,2010). The optimization
problem then consists in finding a policyπ
## ∗
that achieves the
minimum of the value function
## J
## ∗
## (s)=inf
π∈Π
J(π,s),s∈S.(9)
In the resource allocation setting we consider the base station
as a centralized agent taking actions (allocation decisions) on
## R
m
## +
according to some resource allocation policyp(H,x,u).
At each time instant the base station defines the allocation
policy based on estimates of the plant states and channel and
interference conditionsH, as well as on previously used control
inputs. The state of the agent is then given by
s
t
## =[H
t
## ;x
t
## ]=
## [
## H
t
## ;x
## (1)
t
## ...;x
## (m)
t
## ;u
## (1)
t
## ...;u
## (m)
t
## ]
## .
As usual in control systems, the performance of the resource al-
location function is measured by a quadratic cost that penalizes
large deviations from the equilibrium point,
J(π,s)=E
p(h,x)
s
## [
## T
## ∑
t=0
γ
t
x
## ᵀ
t
## Q
t
x
t
## |x
## 0
## =ˆx
## 0
## ]
## .(10)
Here we will make use of policy-based reinforcement learning
algorithms, and thus the resource allocation functionα(h,x)is
first parameterized with some stochastic policyπ(p|s;θ). That
policy is fully specified by some parameter vectorθ∈R
r
, i.e.
α(h,x)=π(p|s;θ).(11)
The resource allocation problem can then be written as
min
θ
## E
π(h,x;θ)
x
## 0
## [
## T
## ∑
t=0
γ
t
x
## ᵀ
t
## Q
t
x
t
## |x
## 0
## =ˆx
## 0
## ]
π(h,x;θ)∈P;P=
## {
π(h,x;θ):
m
## ∑
i=1
π
## (i)
## ≤p
max
## }
## (12)
Note that the cost function will now depend on the parameters
θ, allowing us to take
J(θ)=E
π(h,x;θ)
x
## 0
## [
## T
## ∑
t=0
γ
t
x
## ᵀ
t
## Q
t
x
t
## |x
## 0
## =ˆx
## 0
## ]
## .(13)
To find the optimal allocation policy in this setting, at each iter-
ation we will perform approximate gradient descent in the cost
functionJ(θ)(Sutton and Barto,2018, ch. 13). The gradient
descent step is based on some estimate∇
## ˆ
## J(θ
t
)of the gradient
ofJ(θ)with respect toθ, yielding
θ
t+1
## =θ
t
## −β∇
## ˆ
## J(θ
t
## ),(14)
whereβis the step size or learning rate. This is the basic struc-
ture behind policy gradient methods. Note that the update rule
in (14) does not take into account the underlying model of the
agent or the environment — or, in our case, the dynamic model
of the control plants and wireless communication network. The
estimate∇
## ˆ
## J(θ
t
)in (14) is instead computed from the samples
— i.e. actions, state transitions and costs — obtained during
training. That is justified by the policy gradient theorem, ac-
cording to which the gradient of the cost function,∇J(θ
t
), is
proportional to the gradient of the policy,∇π(·;θ
t
), and the
expected return from following that policy. Given that relation,
policy based methods then come up with strategies to sample
actions, costs and states so as to approximate the gradient of
the cost function. In particular, we will consider in this paper
the classic REINFORCE algorithm, in which that estimate will
depend on the actiona
t
taken at timet(Williams,1992;Sutton
et al.,2000),
θ
t+1
## =θ
t
## −βγ
t
## R
t
## ∇π(a
t
## |s
t
## ;θ
t
## )
π(a
t
## |s
t
## ;θ
t
## )
## .(15)
The equation shows that each update of the REINFORCE
algorithm depends on the returnR
t
associated to the actiona
t
taken and the ratio between the gradient of the probability of
executing that action and the probability of doing so (Sutton
and Barto,2018). Moreover, equations (11), (14) and (15)
show that policy-based algorithms are suitable to applications
involving continuous action spaces: policy parameterization
(11) allows us to consider continuous policies directly, and the
policy gradient theorem (14) — (15) gives a strategy to sample
transitions from a continuous space.
There is some flexibility on the choice of the parametersθ, but
in deep reinforcement learning, the parametersθcorrespond
to outputs of a multilayer neural network. This combination
of deep learning with reinforcement learning led to impressive
results in computer science (Mnih et al.,2015;Silver et al.,
2016) and was later extended to other areas. Deep RL has also
been successfully applied in wireless (Eisen et al.,2019;Liang
et al.,2018) and wireless control systems (Demirel et al.,2018;
Leong et al.,2018;Baumann et al.,2018;Lima et al.,2020).
Deep reinforcement learning suffers from a sample complexity
problem, however, which hinders the immediate generalization
of those techniques to large-scale settings. Standard artificial
neural networks consist of successive computations of linear
combinations followed by nonlinear transformations. Deep RL
algorithms must then learn the parameters used in the linear
combinations at each hidden unit in the network. As the dimen-
sion of the input of the neural network — made up by the cur-
rent state of the underlying MDP, associated actions and costs
— grows, the number of parameters to be learned becomes
prohibitively large. To overcome this dimensionality issue, we
can look for some regular structure in the learning problem that
reduces the dimensionality of the training space. In particular,
note that the communication model in the wireless resource
allocation problem (3) defines an underlying graph structure for
the optimization problem. This suggests that we might leverage
graph neural networks to parameterize the resource allocation
function.
## 4. GRAPH NEURAL NETWORKS
We introduce the graph neural network (GNN) as an alternative
to the standard, fully connected neural network to represent our
resource allocation policy. GNNs can be viewed as a general-
## 1
## 2
## 34
## 5
h
## (12)
h
## (11)
h
## (22)
h
## (33)
h
## (44)
h
## (55)
h
## (23)
h
## (13)
h
## (25)
h
## (45)
h
## (15)
h
## (34)
h
## (24)
Fig. 2. Graph defined by the interference model (3).
ization to the popular convolutional neural network (CNN), a
widely used deep learning tool in large scale applications such
as image and speech recognition, in part by exploiting the regu-
lar structure of time and spatial data. In CNNs, the arbitrary lin-
ear operations used in standard deep neural networks (Bishop,
2006, ch. 5) is replaced with linear convolutional filters. This
more controlled structure significantly reduces the number of
overall parameters the model must learn during training, since
the algorithm now learns the coefficients of the corresponding
convolutional filters and not the weights of the linear combi-
nations computed at every neuron in the network. Moreover,
the dimensionality of the filters being learned is invariant to
the size of the input data, making the CNN attractive for large
scale applications. While the convolution employed by CNNs
are naturally suited for processing of temporal or spatial data,
the same does not hold true for inputs without such a regular
structure. However, the wireless control system architecture
considered here nonetheless contains structure embedded in
the fading patternsHthat can be incorporated into the policy
parameterization—namely, this structure may be represented
by a graph.
GNNs generalize the CNN by replacing the standard convolu-
tional filter with a so-called graph convolutional filter (Henaff
et al.,2015;Gama et al.,2019;Ruiz et al.,2019). For a graph
G=(V,E,W)with node and edge setsV={1,...,N},
E={(i,j);i,j∈V}and weight functionW:E→R,
the graph shift operator (GSO) is defined as a matrixS∈
## R
## N×N
that reflects the sparsity of the graph in the sense that
## S
ij
=0ifi=jand(i,j)/∈E. Common examples of
GSOs are the adjacency matrix and the Laplacian matrix. Now
lety=[y
## (1)
## ,...,y
## (N)
]a graph signal with componentsy
## (i)
at nodei∈Vandψ∈R
## K
a graph filter with coefficients
ψ=[ψ
## (1)
## ,...,ψ
## (K)
]. The application of filterψto graph
signalyproduces a vectorz∈R
## N
with components
z
j
## :=[ψ
## ∗S
y]=
## K
## ∑
k=0
ψ
## (K)
## [S
## K
y]
j
## .(16)
Note that the graph convolution in (16) reflects the local struc-
ture of the graph; we will haveS
## K
ij
=0only if nodejis ak-hop
neighbor ofi(Kipf and Welling,2016).
GNNs are then composed of a series of (hidden) layers that
combine graph convolutions and nonlinear operations. Each
hidden layerltakes as input a graph signaly
l
produced by the
previous layer and outputs a graph signaly
l+1
calculated by a

2638 Vinicius Lima  et al. / IFAC PapersOnLine 53-2 (2020) 2634–2641
graph convolution followed by a nonlinear operation,
y
l+1
## =φ
l
## (ψ
l∗S
y
l
## ).(17)
The nonlinear operationφ
l
may be any function that respects
the local structure inS(Ruiz et al.,2019).
Recall the random fading interference patterns of the wireless
network underling the control system at timetas denoted by
## H
t
. We may use the matrixH
t
to define a graphG
t
with nodes
V={1,...,m}given by themplants and edges weighted
by a functionW
t
## ((i,j)):=h
## (ij)
t
with GSO operatorS
t
## :=
## H
t
—see Fig. 2. Observe that while in standard applications
of GNNs, e.g. (Gama et al.,2019), the graphGis fixed, here
the graph defined by the interference model in (3) is randomly
distributed. Hence we make use of the notion of random edge
GNNs (REGNNs) introduced by (Eisen and Ribeiro,2019).
Further define the input graph signal to be the plant states
y
## 0
## =[x
## (1)
t
## ,...,x
## (m)
t
]. The output of the REGNN is then given
by
z
t
## =φ
## L
## (ψ
## L∗H
t
## (...φ
## 1
## (ψ
## 1∗H
t
x
t
## )...)).
## (18)
This output may then be used to parameterize the policy dis-
tributionπ(p|s
t
;θ)in (11)—e.g. success probability of a
Bernoulli distribution—whereθ:=[ψ
## 1
## ,...,ψ
## L
]contains the
filter coefficients that define the REGNN. Note that, similar to
the case with CNNs, here we need to learn only the coefficients
of the graph filters used at each hidden layer; lettingK
l
the
filter length at each layerl=1,...,L, the overall number of
parameters we need to learn will ben
p
## =
## ∑
## L
l=1
## K
l
## . Contrary
to standard neural networks,n
p
is independent ofm.
The resulting procedure is shown in Algorithm 1.
Algorithm 1:RL/ GNNs for resource allocation in wire-
less control systems (adapted from (Sutton and Barto,
## 2018)).
Required:HorizonT; number of episodesN. System
dynamics, communication model and cost
functionJ(x,u,α)are used to simulate the
environment but are unknown to the agent.
Result:Resource allocation policy.
1initialization: load initial training / parameter setΘ
## /
## *
loops over episodes
## *
## /
2forii=1,...,Ndo
## /
## *
T-step horizon simulation
## *
## /
3generates complete episode using current policy:
## 4x
## 0
## ,H
## 0
## ,α
## 0
## ,r
## 1
## ,...,x
## T−1
## ,H
## T−1
## ,α
## T−1
## ,r
## T
## 5
whilet<Tdo
## /
## *
calculates cost-to-go
## *
## /
## 6R
t
## ←
## ∑
## T
k=t+1
γ
k−t−1
r
k
## /
## *
updates policy parameters
## *
## /
## 7θ←θ−βγ
t
## R
t
## ∇lnπ(α
t
## |s
t
## ;θ)
## 8end
## 9end
## 5. NUMERICAL EXPERIMENTS
We now present some numerical experiments to illustrate the
use of reinforcement learning in combination with graph neural
networks for resource allocation in wireless control systems.
We consider a system made up bymscalar, independent, un-
stable plants sharing a total power budgetp
max
. Plant dynamics
## 00.511.52
## 10
## 4
## 3
## 3.5
## 4
## 4.5
## 5
## 5.5
## 6
## 6.5
## 7
## 10
## 4
Fig. 3. Finite horizon cost (7) during learning phase.
are linear and randomly sampled from the interval[1.01,1.2]
The channel statesh
## (ij)
consist of a path fading termh
## (ij)
p
depending on the distance between transmitter and receiver,
and a fast fading componenth
## (ij)
f
randomly sampled from a
Rayleigh distribution with parameterμ=1. Thus, the fading
and interference conditions experienced by plantiare given by
h
## (ij)
## =h
## (ij)
p
h
## (ij)
f
## .(19)
For the numerical experiments we consider that the controller
does not act when the transmission fails, that is, ̃u
## (i)
t
=0, and
use a standard REINFORCE algorithm (Williams,1992;Sutton
et al.,2000) to learn an allocation policy. Moreover the resource
allocation decision is based on estimates of plant states, that is
the allocation policy receives as inputs ̃x
t
with
## ̃x
t
## =x
t
## +w
## (o)
t
## (20)
wherew
## (o)
t
is an observation noise term with covariance matrix
## W
obs
. Here, we tookW
obs
=1andσ=1(4). During the
training phase we considered a finite horizonT=10, but
during the test phase we considered a longer simulation time
T=30. At each iteration of the algorithm we used a sample
with batch size of 100 and adopted a learning rateβ=5×10
## −4
## .
First we considered a setting where each plant has a dedicated
receiver, leading to an ad-hoc network. Plants are spatially
distributed according to an uniform distributionU(−m,m),
with receivers randomly assigned to positions sampled from
U(−m/10,m/10)around the corresponding transmitter. The
interference and fading conditions are computed according to
(3), and the plants share a total power budgetp
max
## =
m
## 2
## . More-
over, the initial states of the plants follow a normal distribution
with mean 0 and variance 5, i.e.x
## 0
∼N(0,5). Figures 3 and
4 show the evolution of the cost at each iteration during the
training phase form=30plants. As expected, the overall cost
of each episode decreases as the agent collects more experience,
but the algorithm converged rather quickly when the policy
is parameterized with (random edge) Graph Neural Networks.
For this problem we considered a multivariate Gaussian policy
with means scaled by a softmax procedure so as to respect the
instantaneous power budget (7). After the training phase, the
learned allocation policy was tested with a larger simulation
horizon (T=30) and compared with some baseline heuristics,
namely dividing power equally among all the plants and ran-

Vinicius Lima  et al. / IFAC PapersOnLine 53-2 (2020) 2634–2641 2639
graph convolution followed by a nonlinear operation,
y
l+1
## =φ
l
## (ψ
l∗S
y
l
## ).(17)
The nonlinear operationφ
l
may be any function that respects
the local structure inS(Ruiz et al.,2019).
Recall the random fading interference patterns of the wireless
network underling the control system at timetas denoted by
## H
t
. We may use the matrixH
t
to define a graphG
t
with nodes
V={1,...,m}given by themplants and edges weighted
by a functionW
t
## ((i,j)):=h
## (ij)
t
with GSO operatorS
t
## :=
## H
t
—see Fig. 2. Observe that while in standard applications
of GNNs, e.g. (Gama et al.,2019), the graphGis fixed, here
the graph defined by the interference model in (3) is randomly
distributed. Hence we make use of the notion of random edge
GNNs (REGNNs) introduced by (Eisen and Ribeiro,2019).
Further define the input graph signal to be the plant states
y
## 0
## =[x
## (1)
t
## ,...,x
## (m)
t
]. The output of the REGNN is then given
by
z
t
## =φ
## L
## (ψ
## L∗H
t
## (...φ
## 1
## (ψ
## 1∗H
t
x
t
## )...)).
## (18)
This output may then be used to parameterize the policy dis-
tributionπ(p|s
t
;θ)in (11)—e.g. success probability of a
Bernoulli distribution—whereθ:=[ψ
## 1
## ,...,ψ
## L
]contains the
filter coefficients that define the REGNN. Note that, similar to
the case with CNNs, here we need to learn only the coefficients
of the graph filters used at each hidden layer; lettingK
l
the
filter length at each layerl=1,...,L, the overall number of
parameters we need to learn will ben
p
## =
## ∑
## L
l=1
## K
l
## . Contrary
to standard neural networks,n
p
is independent ofm.
The resulting procedure is shown in Algorithm 1.
Algorithm 1:RL/ GNNs for resource allocation in wire-
less control systems (adapted from (Sutton and Barto,
## 2018)).
Required:HorizonT; number of episodesN. System
dynamics, communication model and cost
functionJ(x,u,α)are used to simulate the
environment but are unknown to the agent.
Result:Resource allocation policy.
1initialization: load initial training / parameter setΘ
## /
## *
loops over episodes
## *
## /
2forii=1,...,Ndo
## /
## *
T-step horizon simulation
## *
## /
3generates complete episode using current policy:
## 4x
## 0
## ,H
## 0
## ,α
## 0
## ,r
## 1
## ,...,x
## T−1
## ,H
## T−1
## ,α
## T−1
## ,r
## T
## 5
whilet<Tdo
## /
## *
calculates cost-to-go
## *
## /
## 6R
t
## ←
## ∑
## T
k=t+1
γ
k−t−1
r
k
## /
## *
updates policy parameters
## *
## /
## 7θ←θ−βγ
t
## R
t
## ∇lnπ(α
t
## |s
t
## ;θ)
## 8end
## 9end
## 5. NUMERICAL EXPERIMENTS
We now present some numerical experiments to illustrate the
use of reinforcement learning in combination with graph neural
networks for resource allocation in wireless control systems.
We consider a system made up bymscalar, independent, un-
stable plants sharing a total power budgetp
max
. Plant dynamics
## 00.511.52
## 10
## 4
## 3
## 3.5
## 4
## 4.5
## 5
## 5.5
## 6
## 6.5
## 7
## 10
## 4
Fig. 3. Finite horizon cost (7) during learning phase.
are linear and randomly sampled from the interval[1.01,1.2]
The channel statesh
## (ij)
consist of a path fading termh
## (ij)
p
depending on the distance between transmitter and receiver,
and a fast fading componenth
## (ij)
f
randomly sampled from a
Rayleigh distribution with parameterμ=1. Thus, the fading
and interference conditions experienced by plantiare given by
h
## (ij)
## =h
## (ij)
p
h
## (ij)
f
## .(19)
For the numerical experiments we consider that the controller
does not act when the transmission fails, that is, ̃u
## (i)
t
=0, and
use a standard REINFORCE algorithm (Williams,1992;Sutton
et al.,2000) to learn an allocation policy. Moreover the resource
allocation decision is based on estimates of plant states, that is
the allocation policy receives as inputs ̃x
t
with
## ̃x
t
## =x
t
## +w
## (o)
t
## (20)
wherew
## (o)
t
is an observation noise term with covariance matrix
## W
obs
. Here, we tookW
obs
=1andσ=1(4). During the
training phase we considered a finite horizonT=10, but
during the test phase we considered a longer simulation time
T=30. At each iteration of the algorithm we used a sample
with batch size of 100 and adopted a learning rateβ=5×10
## −4
## .
First we considered a setting where each plant has a dedicated
receiver, leading to an ad-hoc network. Plants are spatially
distributed according to an uniform distributionU(−m,m),
with receivers randomly assigned to positions sampled from
U(−m/10,m/10)around the corresponding transmitter. The
interference and fading conditions are computed according to
(3), and the plants share a total power budgetp
max
## =
m
## 2
## . More-
over, the initial states of the plants follow a normal distribution
with mean 0 and variance 5, i.e.x
## 0
∼N(0,5). Figures 3 and
4 show the evolution of the cost at each iteration during the
training phase form=30plants. As expected, the overall cost
of each episode decreases as the agent collects more experience,
but the algorithm converged rather quickly when the policy
is parameterized with (random edge) Graph Neural Networks.
For this problem we considered a multivariate Gaussian policy
with means scaled by a softmax procedure so as to respect the
instantaneous power budget (7). After the training phase, the
learned allocation policy was tested with a larger simulation
horizon (T=30) and compared with some baseline heuristics,
namely dividing power equally among all the plants and ran-
## 00.20.40.60.811.21.41.61.82
## 10
## 4
## 3
## 4
## 5
## 6
## 7
## 8
## 9
## 10
## 11
## 10
## 4
## Equal
## MLP
## GNN
Fig. 4. Finite horizon cost (7) during learning phase for leaned
policy using GNNs (blue), learned policy using multilayer
perceptrons (yellow) and dividing power equally among
all plants (orange).
## 01020304050
## 0
## 0.5
## 1
## 1.5
## 2
## 2.5
## 10
## 7
## GNN
equal
## MLP
random
Fig. 5. Cost comparison between the learned allocation us-
ing GNNs (blue), learned allocation using multilayer per-
ceptrons (yellow), distributing power equally among the
plants (orange), and distributing power randomly accord-
ing to a Dirichlet distribution (purple).
domly allocating power according to a Dirichlet distribution.
The comparison is summarized in Figure 5. Notice that the
learned allocation policy using GNNs performs better than all
the heuristics in this setting, whereas the policy parameterized
with fully connected neural networks or multilayer perceptrons
(MLPs) does not perform well possibly due to the dimension-
ality of the inputs (mplant states andm
## 2
channel interference
conditions) as well as the outputs (continuous allocation deci-
sion formplants) in this setting.
Next we considered the multi-cell problem described in Section
- In our simulations we considered first a system made up by
n=5base stations withk=5users per station for a total of
m=25plants. Base stations are distributed spatially according
to an uniform distributionU(−m,m), and users are assigned
to the nearest base. Note that, when compared with the ad-hoc
setting, this problem is more challenging since the plants share
## 00.511.52
## 10
## 4
## 5500
## 6000
## 6500
## 7000
## 7500
## 8000
Fig. 6. Finite horizon cost during training (multi-cell configura-
tion with 25 plants).
a transmitter and thus interference conditions make it difficult
for nearby plants to receiver their packets without collision. In
this setting, we consider then a type of scheduling problem,
with the agent taking binary decisions and considering whether
to send or not an information packet with some powerp
## 0
## . The
power allocation decision in this case takes the form
α
i
t
## ∈{0,1}(21)
with the corresponding SNIR given by
## SNIR
## (i)
## =
h
## (ii)
α
## (i)
(H)p
## 0
σ
## 2
## +
## ∑
j=i
h
## (ji)
α
## (j)
(H)p
## 0
## .(22)
To model this policy, we consider a Bernoulli distribution
where the success probability for each plant is output by a
graph neural network. Furthermore we tookp
## 0
## =7,σ=1
andW
obs
=1. Figure 6 shows the evolution of the finite
horizon, quadratic cost (7) during training phase with a learning
rateβ=5×10
## −4
and optimization horizonT=10. As
the number of iterations increases, the agent collects more
experience and performance improves. REINFORCE, however,
has rather poor sample complexity, and we expect to see faster
convergence and improved performance when using state-of-
the-art reinforcement learning algorithms.
After the learning phase, we compared the learned policy
against some baseline heuristics and with a longer simulation
horizonT=30. Results are summarized in Figure 7, where we
show the finite horizon quadratic cost (7) for the learned policy
using GNNs (blue), learned policy using multilayer perceptrons
(yellow), randomly selecting some plants to transmit (purple)
and allowing plants to transmit when their state is above a
certain threshold (orange). Each point in the graph corresponds
to an average of 100 simulations with initial pointsx
i
## 0
sampled
from a normal distributionN(0,5). In this setting, learned
policies parameterized with GNNs and MLPs outperformed the
baseline heuristics.
Next we scaled simulations to consider a setting with 15 base
stations and 5 users per station. Simulation results are sum-
marized in Figures 8 and 9. Figure 8 shows the finite hori-
zon cost per iteration during the training phase for the policy
parameterized with GNNs and MLPs. Using GNNs not only
makes convergence faster, as can be seen in Figure 8, but also
provides overall better performance when compared against

2640 Vinicius Lima  et al. / IFAC PapersOnLine 53-2 (2020) 2634–2641
## 01020304050
## 5
## 6
## 7
## 8
## 9
## 10
## 11
## 12
## 13
## 14
## 10
## 5
## GNN
control-triggered
## MLP
random selection
Fig. 7. Cost comparison between the learned allocation using
GNNs (blue), learned allocation using standard neural net-
works / multilayer perceptrons (yellow), randomly choos-
ing some plants to transmit (purple), and transmitting
when the plant state is above a certain threshold (orange)
for a multi-cell network with 5 base stations and 5 users
per station.
## 00.20.40.60.811.21.41.61.82
## 10
## 4
## 2.3
## 2.4
## 2.5
## 2.6
## 2.7
## 2.8
## 2.9
## 10
## 4
## GNN
## MLP
Fig. 8. Finite horizon cost during training for the policy param-
eterized with GNNs (blue) and standard neural networks
(yellow) for a multi-cell configuration with 75 plants.
both baseline solutions and a policy parameterized with MLPs
in this larger scale scenario as Figure 9 shows.
## 6. CONCLUSION
In this paper we discussed the use of reinforcement learning
in tandem with graph neural networks (GNNs) to learn model-
free allocation policies in wireless control systems. Resource
allocation problems are usually challenging, leading to the re-
cent widespread use of machine learning techniques to approx-
imate optimal allocation policies. Deep reinforcement learning
in particular has achieved significant success in this setting, but
sampling complexity limits the applicability of traditional deep
RL algorithms to large-scale wireless control problems. Here,
we proposed to use GNNs instead of deep neural networks to
parameterize the resource allocation policy. GNNs depend on
## 01020304050
## 3
## 3.5
## 4
## 4.5
## 5
## 5.5
## 6
## 6.5
## 10
## 6
## GNN
control-triggered
## MLP
random selection
Fig. 9. Cost comparison between the learned allocation using
GNNs (blue), learned allocation using multilayer percep-
trons (yellow), randomly choosing some plants to transmit
(purple), and transmitting when the plant state is above a
certain threshold (orange) for a multi-cell network with 15
base stations and 5 users per station.
a smaller number of parameters while exploring local structure
in the underlying communication network, allowing us to scale
simulations to higher dimension settings. Numerical results
show strong performance of the proposed approach when com-
pared with baseline solutions. Moreover, the allocation policy
parameterized with GNNs performed as good as or even better
than a policy parameterized with standard neural networks,
especially in very large scale settings. It is worth pointing out
that the problems described here might be more adequate to a
distributed setting, where local agents share some information
structure but decide locally how to distribute resources among
the plants in their vicinity. That is a problem that we plan
to explore next, with graph neural networks making a natural
candidate to learn resource allocation policies in that distributed
setting.
## REFERENCES
Dominik Baumann, Jia-Jie Zhu, Georg Martius, and Sebastian Trimpe. Deep
reinforcement learning for event-triggered control. In2018 IEEE Confer-
ence on Decision and Control (CDC), pages 943–950, Dec 2018.
Christopher M. Bishop.Chapter 5 - Neural Networks. Springer-Verlag, Berlin,
## Heidelberg, 2006.
Yaxin Cao and Victor O. K. Li. Scheduling algorithms in broadband wireless
networks.Proceedings of the IEEE, 89(1):76–87, Jan 2001.
## Themistoklis Charalambous, Ayca Ozcelikkale, Mario Zanon, Paolo Falcone,
and Henk Wymeersch.  On the resource allocation problem in wireless
networked control systems.  In2017 IEEE 56th Annual Conference on
Decision and Control (CDC), pages 4147–4154, December 2017.
Burak Demirel, Arunselvan Ramaswamy, Daniel E. Quevedo, and Holger Karl.
DeepCAS: A Deep Reinforcement Learning Algorithm for Control-Aware
Scheduling.IEEE Control Systems Letters, 2(4):737–742, October 2018.
Mark Eisen and Alejandro Ribeiro. Optimal wireless resource allocation with
random edge graph neural networks, 2019.
Mark Eisen, Clark Zhang, Luiz F. O. Chamon, Daniel D. Lee, and Alejandro
Ribeiro. Learning optimal resource allocations in wireless systems.IEEE
Transactions on Signal Processing, 67(10):2775–2790, May 2019.
Atilla Eryilmaz and Rayadurgam Srikant.  Fair resource allocation in wire-
less networks using queue-length-based scheduling and congestion control.
IEEE/ACM Transactions on Networking, 15(6):1333–1344, Dec 2007.

Vinicius Lima  et al. / IFAC PapersOnLine 53-2 (2020) 2634–2641 2641
## 01020304050
## 5
## 6
## 7
## 8
## 9
## 10
## 11
## 12
## 13
## 14
## 10
## 5
## GNN
control-triggered
## MLP
random selection
Fig. 7. Cost comparison between the learned allocation using
GNNs (blue), learned allocation using standard neural net-
works / multilayer perceptrons (yellow), randomly choos-
ing some plants to transmit (purple), and transmitting
when the plant state is above a certain threshold (orange)
for a multi-cell network with 5 base stations and 5 users
per station.
## 00.20.40.60.811.21.41.61.82
## 10
## 4
## 2.3
## 2.4
## 2.5
## 2.6
## 2.7
## 2.8
## 2.9
## 10
## 4
## GNN
## MLP
Fig. 8. Finite horizon cost during training for the policy param-
eterized with GNNs (blue) and standard neural networks
(yellow) for a multi-cell configuration with 75 plants.
both baseline solutions and a policy parameterized with MLPs
in this larger scale scenario as Figure 9 shows.
## 6. CONCLUSION
In this paper we discussed the use of reinforcement learning
in tandem with graph neural networks (GNNs) to learn model-
free allocation policies in wireless control systems. Resource
allocation problems are usually challenging, leading to the re-
cent widespread use of machine learning techniques to approx-
imate optimal allocation policies. Deep reinforcement learning
in particular has achieved significant success in this setting, but
sampling complexity limits the applicability of traditional deep
RL algorithms to large-scale wireless control problems. Here,
we proposed to use GNNs instead of deep neural networks to
parameterize the resource allocation policy. GNNs depend on
## 01020304050
## 3
## 3.5
## 4
## 4.5
## 5
## 5.5
## 6
## 6.5
## 10
## 6
## GNN
control-triggered
## MLP
random selection
Fig. 9. Cost comparison between the learned allocation using
GNNs (blue), learned allocation using multilayer percep-
trons (yellow), randomly choosing some plants to transmit
(purple), and transmitting when the plant state is above a
certain threshold (orange) for a multi-cell network with 15
base stations and 5 users per station.
a smaller number of parameters while exploring local structure
in the underlying communication network, allowing us to scale
simulations to higher dimension settings. Numerical results
show strong performance of the proposed approach when com-
pared with baseline solutions. Moreover, the allocation policy
parameterized with GNNs performed as good as or even better
than a policy parameterized with standard neural networks,
especially in very large scale settings. It is worth pointing out
that the problems described here might be more adequate to a
distributed setting, where local agents share some information
structure but decide locally how to distribute resources among
the plants in their vicinity. That is a problem that we plan
to explore next, with graph neural networks making a natural
candidate to learn resource allocation policies in that distributed
setting.
## REFERENCES
Dominik Baumann, Jia-Jie Zhu, Georg Martius, and Sebastian Trimpe. Deep
reinforcement learning for event-triggered control. In2018 IEEE Confer-
ence on Decision and Control (CDC), pages 943–950, Dec 2018.
Christopher M. Bishop.Chapter 5 - Neural Networks. Springer-Verlag, Berlin,
## Heidelberg, 2006.
Yaxin Cao and Victor O. K. Li. Scheduling algorithms in broadband wireless
networks.Proceedings of the IEEE, 89(1):76–87, Jan 2001.
## Themistoklis Charalambous, Ayca Ozcelikkale, Mario Zanon, Paolo Falcone,
and Henk Wymeersch.  On the resource allocation problem in wireless
networked control systems.  In2017 IEEE 56th Annual Conference on
Decision and Control (CDC), pages 4147–4154, December 2017.
Burak Demirel, Arunselvan Ramaswamy, Daniel E. Quevedo, and Holger Karl.
DeepCAS: A Deep Reinforcement Learning Algorithm for Control-Aware
Scheduling.IEEE Control Systems Letters, 2(4):737–742, October 2018.
Mark Eisen and Alejandro Ribeiro. Optimal wireless resource allocation with
random edge graph neural networks, 2019.
Mark Eisen, Clark Zhang, Luiz F. O. Chamon, Daniel D. Lee, and Alejandro
Ribeiro. Learning optimal resource allocations in wireless systems.IEEE
Transactions on Signal Processing, 67(10):2775–2790, May 2019.
Atilla Eryilmaz and Rayadurgam Srikant.  Fair resource allocation in wire-
less networks using queue-length-based scheduling and congestion control.
IEEE/ACM Transactions on Networking, 15(6):1333–1344, Dec 2007.
Fernando Gama, Antonio G. Marques, Geert Leus, and Alejandro Ribeiro.
Convolutional neural network architectures for signals supported on graphs.
IEEE Transactions on Signal Processing, 67(4):1034–1049, Feb 2019.
Konstantinos Gatsis, Miroslav Pajic, Alejandro Ribeiro, and George. J. Pappas.
Opportunistic Control Over Shared Wireless Channels.IEEE Transactions
on Automatic Control, 60(12):3140–3155, December 2015.
Mikael Henaff, Joan Bruna, and Yann LeCun. Deep convolutional networks on
graph-structured data, 2015.
Onesimo Hernandez-Lerma and Jean B. Lasserre.Discrete-Time Markov
Control Processes: Basic Optimality Criteria.  Stochastic Modelling and
Applied Probability. Springer-Verlag, New York, 1996.
Joao P. Hespanha, Payam Naghshtabrizi, and Yonggang Xu.  A Survey of
Recent Results in Networked Control Systems.Proceedings of the IEEE,
## 95(1):138–162, January 2007.
Thomas N. Kipf and Max Welling. Semi-supervised classification with graph
convolutional networks, 2016.
Mengyuan Lee, Guanding Yu, and Geoffrey Ye Li.   Graph embedding
based wireless link scheduling with few training samples.arXiv preprint
arXiv:1906.02871, 2019.
Alex S. Leong, Arunselvan Ramaswamy, Daniel E. Quevedo, Holger Karl, and
Ling Shi. Deep Reinforcement Learning for Wireless Sensor Scheduling in
Cyber-Physical Systems.ArXiv e-prints, September 2018.
Fei Liang, Cong Shen, Wei Yu, and Feng Wu.  Towards Optimal Power
Control via Ensembling Deep Neural Networks.arXiv e-prints, art.
arXiv:1807.10025, Jul 2018.
Vinicius Lima, Mark Eisen, Konstantinos Gatsis, and Alejandro Ribeiro. Re-
source allocation in wireless control systems via deep policy gradient, 2020.
To be presented at the 2020 IEEE Workshop on Signal Processing Advances
in Wireless Communications (SPAWC).
## Volodymyr Mnih, Koray Kavukcuoglu, David Silver, Andrei A. Rusu, Joel
## Veness, Marc G. Bellemare, Alex Graves, Martin Riedmiller, Andreas K.
## Fidjeland, Georg Ostrovski, Stig Petersen, Charles Beattie, Amir Sadik,
## Ioannis Antonoglou, Helen King, Dharshan Kumaran, Daan Wierstra, Shane
Legg, and Demis Hassabis. Human-level control through deep reinforce-
ment learning.Nature, 518(7540):529–533, February 2015.
Pangun Park, Sinem Coleri Ergen, Carlo Fischione, Chenyang Lu, and
Karl Henrik Johansson. Wireless Network Design for Control Systems: A
Survey.IEEE Communications Surveys Tutorials, 20(2):978–1013, 2018.
Henrik Rehbinder and Martin Sanfridson. Scheduling of a limited communica-
tion channel for optimal control.Automatica, 40(3):491–500, March 2004.
Luana Ruiz, Fernando Gama, Antonio G. Marques, and Alejandro Ribeiro.
Invariance-preserving localized activation functions for graph neural net-
works, 2019.
Franco Scarselli, Marco Gori, Ah Chung Tsoi, Markus Hagenbuchner, and
Gabriele Monfardini. The graph neural network model.IEEE Transactions
on Neural Networks, 20(1):61–80, Jan 2009.
Yifei Shen, Yuanming Shi, Jun Zhang, and Khaled B Letaief. A graph neural
network approach for scalable wireless power control.arXiv preprint
arXiv:1907.08487, 2019.
Ling Shi, Peng Cheng, and Jiming Chen. Optimal Periodic Sensor Scheduling
With Limited Resources.IEEE Transactions on Automatic Control, 56(9):
## 2190–2195, September 2011.
## David Silver, Aja Huang, Christopher J. Maddison, Arthur Guez, Laurent
Sifre, George van den Driessche, Julian Schrittwieser, Ioannis Antonoglou,
## Veda Panneershelvam, Marc Lanctot, Sander Dieleman, Dominik Grewe,
## John Nham, Nal Kalchbrenner, Ilya Sutskever, Timothy Lillicrap, Madeleine
Leach, Koray Kavukcuoglu, Thore Graepel, and Demis Hassabis. Mastering
the game of go with deep neural networks and tree search.Nature, 529:484–
## 503, 2016.
Richard S. Sutton and Andrew G. Barto.Reinforcement Learning. The MIT
Press, second edition edition, November 2018.
Richard S. Sutton, David Mcallester, Satinder Singh, and Yishay Mansour.
Policy gradient methods for reinforcement learning with function approxi-
mation. InIn Advances in Neural Information Processing Systems 12, pages
1057–1063. MIT Press, 2000.
Csaba Szepesvári. Algorithms for reinforcement learning.Synthesis Lectures
on Artificial Intelligence and Machine Learning, 4(1):1–103, jan 2010.
Ronald J. Williams. Simple statistical gradient-following algorithms for con-
nectionist reinforcement learning.Machine Learning, 8(3):229–256, May
## 1992.

## 1
Graph Neural Networks for Scalable Radio
Resource Management: Architecture Design and
## Theoretical Analysis
Yifei Shen,Student Member,IEEE, Yuanming Shi,Member,IEEE, Jun Zhang,Senior Member,IEEE, and
Khaled B. Letaief,Fellow,IEEE
Abstract—Deep learning has recently emerged as a disruptive
technology   to   solve   challenging   radio   resource   management
problems  in  wireless  networks.  However,  the  neural  network
architectures  adopted  by  existing  works  suffer  from  poor  scal-
ability  and  generalization,  and  lack  of  interpretability.  A  long-
standing  approach  to  improve  scalability  and  generalization  is
to  incorporate  the  structures  of  the  target  task  into  the  neural
network  architecture.  In  this  paper,  we  propose  to  apply  graph
neural   networks   (GNNs)   to   solve   large-scale   radio   resource
management  problems,  supported  by  effective  neural  network
architecture design and theoretical analysis. Specifically, we first
demonstrate   that   radio   resource   management   problems   can
be  formulated  as  graph  optimization  problems  that  enjoy  a
universal permutation equivariance property. We then identify a
family of neural networks, namedmessage passing graph neural
networks(MPGNNs). It is demonstrated that they not only satisfy
the  permutation  equivariance  property,  but  also  can  generalize
to  large-scale  problems,  while  enjoying  a  high  computational
efficiency.   For   interpretablity   and   theoretical   guarantees,   we
prove  the  equivalence  between  MPGNNs  and  a  family  of  dis-
tributed  optimization  algorithms,  which  is  then  used  to  analyze
the  performance  and  generalization  of  MPGNN-based  methods.
Extensive  simulations,  with  power  control  and  beamforming  as
two  examples,  demonstrate  that  the  proposed  method,  trained
in an unsupervised manner with unlabeled samples, matches or
even  outperforms  classic  optimization-based  algorithms  without
domain-specific  knowledge.  Remarkably,  the  proposed  method
is  highly  scalable  and  can  solve  the  beamforming  problem  in
an  interference  channel  with1000transceiver  pairs  within6
milliseconds  on  a  single  GPU.
Index Terms—Radio resource management, wireless networks,
graph   neural   networks,   distributed   algorithms,   permutation
equivariance.
## I.  INTRODUCTION
Radio  resource  management,  e.g.,  power  control  [2]  and
beamforming  [3],  plays  a  crucial  role  in  wireless  networks.
Unfortunately,  many  of  these  problems  are  non-convex  and
The  materials  in  this  paper  were  presented  in  part  at  the  IEEE  Global
Communications  Conference  (Globecom)  Workshops,  2019  [1].  This  work
was  supported  by  the  General  Research  Fund  (Project  No.  16210719)  from
the Research Grants Council of Hong Kong.
Y.  Shen  and  K.  B.  Letaief  are  with  the  Department  of  Electronic  and
Computer  Engineering,  Hong  Kong  University  of  Science  and  Technology,
Hong Kong (E-mail: {yshenaw, eekhaled}@ust.hk). K. B. Letaief is also with
Peng Cheng Lab in Shenzhen. Y. Shi is with the School of Information Science
and Technology, ShanghaiTech University, Shanghai 201210, China (E-mail:
shiym@shanghaitech.edu.cn). J. Zhang is with the Department of Electronic
and Information Engineering, The Hong Kong Polytechnic University, Hong
Kong (E-mail: jun-eie.zhang@polyu.edu.hk). (The corresponding author is J.
## Zhang.)
computationally challenging. Moreover, they need to be solved
in a real-time manner given the time-varying wireless channels
and  the  latency  requirement  of  many  mobile  applications.
Great  efforts  have  been  put  forward  to  develop  effective
algorithms for these challenging problems. Existing algorithms
are mainly based on convex optimization approaches [4], [5],
which  have  a  limited  capability  in  dealing  with  non-convex
problems  and  scale  poorly  with  the  problem  size.  Problem
specific  algorithms  can  be  developed,  which,  however,  is  a
laborious process and requires much problem specific knowl-
edge.
Inspired  by  the  recent  successes  of  deep  learning  in  many
application  domains,  e.g.,  computer  vision  and  natural  lan-
guage  processing  [6],  researchers  have  attempted  to  apply
deep  learning  based  methods,  particularly,  “learning  to  op-
timize”  approaches,  to  solve  difficult  optimization  problems
in  wireless  networks  [7]–[15].  The  goal  of  such  methods  is
to  achieve  near-optimal  performance  in  a  real-time  manner
without  domain  knowledge,  i.e.,  to  automate  the  algorithm
design  process.  There  are  two  common  paradigms  on  this
topic [16], [17]. The first one is “end-to-end learning”, which
directly employs a neural network to approximate the optimal
solution  of  an  optimization  problem.  For  example,  in  [7],
to  solve  the  power  control  problem,  a  multi-layer  perceptron
(MLP) was used to approximate the input-output mapping of
the classic weighted minimum mean square error (WMMSE)
algorithm  [18]  to  speed  up  the  computation.  The  second
paradigm is “learning alongside optimization”, which replaces
an  ineffective  policy  in  a  traditional  algorithm  with  a  neural
network.  For  example,  an  MLP  was  utilized  in  [11]  to  re-
place  the  pruning  policy  in  the  branch-and-bound  algorithm.
Accordingly, significant speedup and performance gain in the
access  point  selection  problem  was  achieved  compared  with
the optimization-based methods in [19], [20].
A  key  design  ingredient  underlying  both  paradigms  of
“learning  to  optimize”  is  the  neural  network  architecture.
Most  of  the  existing  works  adopt  MLPs  [7],  [9],  [11],  [21]
or  convolutional  neural  networks  (CNNs)  [8],  [12].  These
architectures  are  inherited  from  the  ones  developed  for  im-
age  processing  tasks  and  thus  are  not  tailored  to  problems
in  wireless  networks.  Although  near-optimal  performance  is
achieved for small-scale wireless networks, they fail to exploit
the  wireless  network  structure  and  thus  suffer  from  poor
scalability  and  generalization  in  large-scale  radio  resource
management problems. Specifically, the performance of these
arXiv:2007.07632v2  [cs.IT]  29 Oct 2020

## 2
methods  degrades  dramatically  when  the  wireless  network
size  becomes  large.  For  example,  it  was  shown  in  [7]  that
the  performance  gap  to  the  WMMSE  algorithm  is2%when
퐾=10and  it  becomes12%when퐾=30.  Moreover,  these
methods  generalize  poorly  when  the  number  of  agents  in
the  test  dataset  is  larger  than  that  in  the  training  dataset.  In
dense  wireless  networks,  resource  management  may  involve
thousands  of  users  simultaneously  and  the  number  of  users
changes  dynamically,  thus,  making  the  wide  application  of
these learning-based methods very difficult.
A  long-standing  idea  to  improve  scalability  and  general-
ization  is  to  incorporate  the  structures  of  the  target  task  into
the  neural  network  architecture  [16],  [21]–[23].  A  prominent
example  is  the  development  of  CNNs  for  computer  vision,
which  is  inspired  by  the  fact  that  the  neighbor  pixels  of  an
image are useful when they are considered together [24]. This
idea has also been successfully applied in many applications,
e.g.,  visual  reasoning  [23],  combinatorial  optimization  [25],
and   route   planning   [26].   To   achieve   better   scalability   of
learning-based  radio  resource  management,  structures  in  a
single-antenna system with homogeneous agents have recently
been exploited for effective neural network architecture design
[10],  [14].  In  static  channels,  observing  that  channel  states
are  deterministic  functions  of  users’  geo-locations  in  a  2D
Euclidean  space,  spatial  convolution  was  developed  in  [10],
which  is  applicable  in  wireless  networks  with  thousands  of
users but cannot handle fading channels. With fading channels,
it was observed that the channel matrix can be viewed as the
adjacency  matrix  of  a  graph  [14].  From  this  perspective,  a
random  edge  graph  neural  network  (REGNN)  operating  on
such  a  graph  was  developed,  which  inhibits  a  good  gener-
alization  property  when  the  number  of  users  in  the  wireless
networks  changes.  However,  in  a  multi-antenna  system  or  a
single-antenna system with heterogeneous agents, the channel
matrix no longer fits the form of an adjacency matrix and the
REGNN cannot be applied.
In  this  paper,  we  address  the  limitations  of  existing  works
by  modeling  wireless  networks  aswireless  channel  graphs
and  develop  neural  networks  to  exploit  the  graph  topology.
Specifically, we treat the agents as nodes in a graph, communi-
cation channels as directed edges, agent specific parameters as
node features, and channel related parameters as edge features.
Subsequently,  low-complexity  neural  network  architectures
operating on wireless channel graphs will be proposed.
Existing works (e.g., [7], [11], [13]) also have another major
limitation,  namely,  they  treat  the  adopted  neural  network  as
a  black  box.  Despite  the  superior  performance  in  specific
applications, it is hard to interpret what is learned by the neural
networks.  To  ensure  reliability,  it  is  crucial  to  understand
when  the  algorithm  works  and  when  it  fails.  Thus,  a  good
theoretical  understanding  is  demanded  for  the  learning-based
radio resource management methods. Compared with learning-
based  methods,  conventional  optimization-based  methods  are
well-studied.  This  inspires  us  to  build  a  relationship  be-
tween  these  two  types  of  methods.  In  particular,  we  shall
prove theequivalencebetween the proposed neural networks
and  a  favorable  family  of  optimization-based  methods.  This
equivalence  will  allow  the  development  of  tractable  analysis
for  the  performance  and  generalization  of  the  learning-based
methods  through  the  study  of  their  equivalent  optimization-
based methods.
## A.  Contributions
In this paper, we develop scalable learning-based methods to
solve radio resource management problems in dense wireless
networks. The major contributions are summarized as follows:
1)  We model wireless networks as wireless channel graphs
and  formulate  radio  resource  management  problems  as
graph  optimization  problems.  We  then  show  that  a  per-
mutation  equivariance  property  holds  in  general  radio
resource  management problems,  which  can be  exploited
for effective neural network architecture design.
2)  We identify a favorable family of neural networks oper-
ating on wireless channel graphs, namely MPGNNs. It is
shown that MPGNNs satisfy the permutation equivariance
property, and have the ability to generalize to large-scale
problems while enjoying a high computational efficiency.
3)  For  an  effective  implementation,  we  propose  awireless
channel  graph  convolution  network(WCGCN)  within
the  MPGNN  class.  Besides  inheriting  the  advantages  of
MPGNNs, the WCGCN enjoys several unique advantages
for  solving  radio  resource  management  problems.  First,
it  can  effectively  exploit  both  agent-related  features  and
channel-related  features  effectively.  Second,  it  is  insen-
sitive  to  the  corruptions  of  features,  e.g.,  channel  state
information (CSI), implying that they can be applied with
partial and imperfect CSI.
4)  To provide interpretability and theoretical guarantees, we
prove the equivalence between MPGNNs and a family of
distributed optimization algorithms, which include many
classic  algorithms  for  radio  resource  management,  e.g.,
WMMSE  [18].  Based  on  this  equivalence,  we  analyze
the  performance  and  generalization  of  MPGNN-based
methods in the weighted sum rate maximization problem.
5)  We  test  the  effectiveness  of  WCGCN  for  power  control
and beamforming problems, training with unlabeled data.
Extensive simulations will demonstrate that the proposed
WCGCN  matches  or  outperforms  classic  optimization-
based  algorithms  without  domain  knowledge,  and  with
significant  speedups.  Remarkably,  WCGCN  can  solve
the  beamforming  problem  with1000users  within6
milliseconds on a single GPU.
## 1
## B.  Notations
Throughout  this  paper,  superscripts¹º
## 퐻
## ,¹º
## 푇
## ,¹º
##  1
de-
note conjugate transpose, transpose, inverse, respectively. The
symbol푋
## ¹푖
## 1
## 푖
## 푛
## º
denotes an element in tensor푋indexed by
## 푖
## 1
## 푖
## 푛
.  For  example,X
## ¹23º
is  the  element  in  the  second
row  third  column  in  matrixX.  The  set  symbolfgin  this
paper  denotes  a  multiset.  A  multiset  is  a2-tuple푋=¹푆푚º
where푆is  the  underlying  set  of푋that  is  formed  from  its
distinct elements, and푚:푆!N
## 1
gives the multiplicity of
## 1
The   codes   to   reproduce   the   simulation   results   are   available   on
https://github.com/yshenaw/GNN-Resource-Management.

## 3
elements.  For  example,f푎푎 푏gis  a  multiset  where  element
푎has multiplicity2and element푏has multiplicity1.
## II.  GRAPHMODELING OFWIRELESSNETWORKS
In  this  section,  we  model  wireless  networks  as  graphs,
and formulate radio resource management problems as graph
optimization problems. Key properties of radio resource man-
agement  problems  will  be  identified,  which  will  then  be
exploited to design effective neural network architectures.
A.  Directed Graphs and Permutation Equivariance Property
A  directed  graph  can  be  represented  as  an  order  pair퐺=
¹푉 퐸º, where푉is the set of nodes and퐸is the set of edges.
Theadjacency  matrixof  a  graph  is  an푛푛matrixA2
f01g
## 푛푛
,  whereA
## 푖푗
=1if  and  only  if¹푖 푗º 2퐸for  all
푖 푗2푉. Let»푛¼=f1푛gand we denote the permutation
operator  as휋:»푛¼ ! »푛¼.  Given  the  permutation휋and  a
graph adjacency matrixA, the permutation of nodes is denoted
by휋 ★Aand defined as
## ¹휋 ★Aº
## ¹휋¹푖
## 1
## º휋¹푖
## 2
## ºº
## =A
## ¹푖
## 1
## 푖
## 2
## º
## 
for index1푖
## 1
## 푖
## 2
 j푉j. Two graphsAandBare said to be
isomorphicif there is a permutation휋such that휋 ★A=B,
and this relationship is denoted byAB.
We  now  introduce  optimization  problems  defined  on  di-
rected  graphs,  and  identify  their  permutation  invariance  and
equivariance  properties.  We  assign  each  node푣
## 푖
## 2푉an
optimization  variable훾
## 푖
2R.  We  denote  the  optimization
variable  asγ=»훾
## 1
## 훾
j푉j
## ¼
## 푇
and  the  permutation  of  the
optimization variable as
## ¹휋 ★γº
## ¹휋¹푖
## 1
## ºº
## =γ
## ¹푖
## 1
## º
## 
The  optimization  problem  defined  on  a  graphAcan  be
written as
## 풬:minimize
γ
푔¹γAºsubject to푄¹γAº 0
## (1)
where푔¹ºrepresents  the  objective  function  and푄¹º
represents the constraint.
AsA휋 ★A,  optimization  problems  defined  on  graphs
have the permutation invariance property as stated below.
Proposition  II.1.(Permutation  invariance)  The  optimization
problem defined in (1) has the following property
푔¹횪Aº=푔¹휋 ★γ 휋 ★Aº  푄¹γAº=푄¹휋 ★γ 휋 ★Aº
for any permutation operator휋.
Proof.Since  adjacency  matricesAand휋 ★Arepresent  the
same  graph,  permutingγandAsimultaneously  is  simply  a
reordering  of  the  variables.  As  a  result,  we  have푔¹횪Aº=
푔¹휋 ★γ 휋 ★Aºand푄¹γAº=푄¹휋 ★γ 휋 ★Aº.
The permutation invariance property of the objective value
and constraint leads to the corresponding property of sublevel
sets. We first define the sublevel sets.
Definition   II.1.(Sublevel  sets)  The훼sublevel  set  of  a
function푓:C
## 푛
!Ris defined as
## R
## 훼
## 푓
## =f푥2dom푓j푓¹푥º 훼g
where dom푓is the feasible domain.
Denote  the  optimal  objective  value  of  (1)  as푧
## 
,  and  the
set  of휖-accurate  solutions  asR
## 푧
## 
## ̧휖
.  Thus,  the  properties  of
sublevel  sets  imply  the  properties  of  near-optimal  solutions.
Specifically, the permutation invariance property of the objec-
tive function implies the permutation equivariance property of
the sub-level sets, which is stated in the next proposition.
Proposition  II.2.(Permutation  equivariance)  DenoteR
## 훼
## 푔
as
the  sublevel  set  of푔¹ºin  (1),  and  define퐹:A↦! R
## 훼
## 푔
## .
## Then,
퐹¹휋 ★Aº=f휋 ★γjγ2 R
## 훼
## 푔
g
for any permutation operator휋.
Remark.The  permutation  equivariance  property  of  sublevel
sets  is  a  direct  result  of  the  permutation  invariance  in  the
objective function. Please refer to Appendix A for a detailed
proof.
In  the  next  subsection,  by  modeling  wireless  networks  as
graphs, we show that the permutation equivariance property is
universal in radio resource management problems.
B.  Wireless Network as a Graph
A  wireless  network  can  be  modeled  as  a  directed  graph
with node and edge features. Naturally, we treat each agent of
a  wireless  network,  e.g.,  a  mobile  user  or  a  base  station,  as
a  node  in  the  graph.  An  edge  is  drawn  from  node푖to  node
푗if there is a direct communication or interference link with
node푖as the transmitter and node푗as the receiver. The node
feature  incorporates  the  properties  of  the  agent,  e.g.,  users’
weights in the weighted sum rate maximization problem [18].
The edge feature includes the properties of the corresponding
channel, e.g., a scalar (or matrix) to denote the channel state
of  a  single-antenna  (or  multi-antenna)  system.  We  call  these
graphs generated by the wireless network topology aswireless
channel  graphs.  Formally,  a  wireless  channel  graph  is  an
ordered  tuple퐺=¹푉 퐸 푠푡º,  where푉is  the  set  of  nodes,
퐸is  the  set  of  edges,푠:푉!C
## 푑
## 1
maps  a  node  to  its
feature, and푡:퐸!C
## 푑
## 2
maps an edge to its feature. Denote
## 푉=f푣
## 1
## 푣
## 2
## 푣
j푉j
g. Also define the node feature matrix as
## Z2C
j푉j푑
## 1
withZ
## ¹푖:º
## =푠¹푣
## 푖
º,  and  the  adjacency  feature
tensor퐴2C
j푉jj푉j푑
## 2
as
## 퐴
## ¹푖푗:º
## =
## (
## 0iff푖 푗g∉퐸
## 푡¹f푖 푗gºotherwise
## (2)
where0is  a  zero  vector  inC
## 푑
## 2
.  Given  the  permutation휋,  a
graph퐺with its node feature matrixZand adjacency feature
tensor퐴, the permutation of nodes is denoted by¹휋★Z 휋★퐴º
and defined as
## ¹휋 ★Zº
## ¹휋¹푖
## 1
## º:º
## =Z
## ¹푖
## 1
## :º
## ¹휋 ★ 퐴º
## ¹휋¹푖
## 1
## º휋¹푖
## 2
## º:º
## =퐴
## ¹푖
## 1
## 푖
## 2
## :º
## 
We assign each node푣
## 푖
2푉an optimization variableγ
## 푖
## 2
## C
## 푛
## .  Let횪=»γ
## 1
## γ
j푉j
## ¼
## 푇
## 2C
j푉j푛
,  then  an  optimization
problem  defined  on  a  wireless  channel  graph  can  be  written
as

## 4
## 1
## 2
## 3
## 4
## 5
## 1
## 2
## 3
## 4
## 5
A transceiver pair as
a node
Direct link
## Interferencelink
Fig. 1.   An illustration of graph modeling of a퐾-user interference channel.
## 풫:minimize
## 횪
푔¹횪Z 퐴ºsubject to푄¹횪Z 퐴º 0
## 
## (3)
where푔¹ºdenotes  the  objective  function  and푄¹º
denotes the constraint.
Next we elaborate the properties of the radio resource man-
agement  problems  on  the  wireless  channel  graphs.  Without
node features or edge features, a wireless channel graph is a
directed graph. As a result, the properties of wireless channel
graphs follow the properties of directed graphs. We elaborate
the permutation equivariance property of problems on wireless
channel  graphs  next.  Define  the  permutation  of  optimization
variable as
## ¹휋 ★횪º
## ¹휋¹푖
## 1
## º:º
## =횪
## ¹푖
## 1
## :º
## 
Similar  to  optimization  problems  on  directed  graphs,  the
ones defined on wireless channel graphs have the permutation
invariance property. As a result, the sub-level sets of푔¹º
in (3) also have the permutation equivariance property, which
is stated below.
Proposition  II.3.(Permutation equivariance) LetR
## 훼
## 푔
denote
the sublevel set of푔¹ºin (3), and define퐹:¹Z 퐴º ↦!R
## 훼
## 푔
## .
## Then,
퐹¹¹휋 ★Z 휋 ★ 퐴ºº=f휋 ★횪j횪2 R
## 훼
## 푔
g
for any permutation operator휋.
Remark.This result establishes a general permutation equiv-
ariance  property  for  radio  resource  management  problems.
Proposition  II.3  is  reduced  to  the  results  in  [14]  ifZis
an  all  one  matrix  and퐴2R
j푉jj푉j1
.  By  modeling  the
node  heterogeneity  intoZ,  Proposition  II.3  is  applicable
to  heterogeneous  agents.  By  introducing  adjacency  feature
tensor instead of using adjacency matrix, this graph modeling
technique  can  incorporate  multi-antenna  channel  states.  The
proof  is  the  same  as  Proposition  II.2  by  simply  changing
notations.
C.  Graph Modeling of퐾-user Interference Channels
In this subsection, as a specific example, we present graph
modeling of a classic radio resource management problem, i.e.,
beamforming for weighted sum rate maximization in a퐾-user
interference  channel.  It  will  be  used  as  the  main  test  setting
for  the  theoretical  study  in  Section  IV-C  and  simulations  in
Section  V.  There  are  in  total퐾transceiver  pairs  where  each
transmitter is equipped with푁
## 푡
antennas and each receiver is
equipped with a single antenna. Letv
## 푘
denote the beamformer
of the푘-th transmitter. The received signal at receiver푘isy
## 푘
## =
h
## 퐻
## 푘푘
v
## 푘
## 푠
## 푘
## ̧
## Í
## 퐾
## 푗≠푘
h
## 퐻
## 푗푘
v
## 푗
## 푠
## 푗
## ̧푛
## 푘
, whereh
## 푗푘
## 2C
## 푁
## 푡
denotes the
channel  state  from  transmitter푗to  receiver푘and푛
## 푘
## 2C
denotes  the  additive  noise  following  the  complex  Gaussian
distributionCN¹0휎
## 2
## 푘
## º.
The  signal-to-interference-plus-noise  ratio  (SINR)  for  re-
ceiver푘is given by
## SINR
## 푘
## =
jh
## 퐻
## 푘푘
v
## 푘
j
## 2
## Í
## 퐾
## 푗≠푘
jh
## 퐻
## 푗푘
v
## 푗
j
## 2
## ̧휎
## 2
## 푘
## (4)
DenoteV=»v
## 1
## v
## 푘
## ¼
## 푇
## 2C
## 퐾푁
## 푡
as  the  beamforming
matrix.  The  objective  is  to  find  the  optimal  beamformer  to
maximize  the  weighted  sum  rate,  and  the  problem  is  formu-
lated as
maximize
## V
## 퐾
## ∑︁
## 푘=1
## 푤
## 푘
log
## 2
## ¹
## 1 ̧SINR
## 푘
## º
subject tokv
## 푘
k
## 2
## 2
## 푃
max
## 8푘
## (5)
where푤
## 푘
is the weight for the푘-th pair.
a)  Graph  Modeling:We  view  the푘-th  transceiver  pair
as  the푘-th  node  in  the  graph.  As  distant  agents  cause  little
interference, we draw a directed edge from node푗to node푘
only  if  the  distance  between  transmitter푗and  receiver푘is
below  a  certain  threshold퐷.  An  illustration  of  such  a  graph
modeling  is  shown  in  Fig.  1.  The  node  feature  matrixZ2
## C
j푉j¹푁
## 푡
## ̧2º
is given by
## Z
## ¹푘:º
## =»h
## 푘푘
## 푤
## 푘
## 휎
## 2
## 푘
## ¼
## 푇
## 
and the adjacency feature array퐴2C
j푉jj푉j푁
## 푡
is given by
## 퐴
## ¹푗푘:º
## =
## (
## 0iff푗 푘g∉퐸
h
## 푗푘
otherwise

## 5
where02C
## 푁
## 푡
is a zero vector. With notationsZ,퐴, andV,
SINR can be written as
## SINR
## 푘
## =
jZ
## 퐻
## ¹푘1:푁
## 푡
## º
v
## 푘
j
## 2
## Í
## 퐾
## 푗≠푘
jA
## 퐻
## ¹푗푘:º
v
## 푗
j
## 2
## ̧Z
## ¹푘푁
## 푡
## ̧2º
## 
and (5) can be written as
maximize
## V
## 푔¹VZ 퐴º=
## 퐾
## ∑︁
## 푘=1
## Z
## ¹푘푁
## 푡
## ̧1º
log
## 2
## ¹
## 1 ̧SINR
## 푘
## º
subject to푄¹VZ 퐴º=kv
## 푘
k
## 2
## 2
##  푃
max
## 08푘
## (6)
Problem (6) has the permutation equivariance property with
respect toV,Z, and퐴as shown in Proposition II.3. To solve
this  problem  efficiently  and  effectively,  the  adopted  neural
network should exploit the permutation equivariance property,
and incorporate both node features and edge features. We shall
develop an effective neural network architecture to achieve this
goal in the next section.
## III.  NEURALNETWORKARCHITECTUREDESIGN FOR
## RADIORESOURCEMANAGEMENT
In  this  section,  we  endeavor  to  develop  a  scalable  neural
network architecture for radio resource management problems.
A favorable family of GNNs, named,message passing graph
neural  networks,  will  be  identified.  The  key  properties  and
effective implementation will also be discussed.
A.  Optimizing Wireless Networks via Graph Neural Networks
Most   of   existing   works   on   “learning   to   optimize”   ap-
proaches  to  solve  problems  in  wireless  networks  adopted
MLPs  as  the  neural  network  architecture  [7],  [9],  [11].  Al-
though  MLPs  can  approximate  well-behaved  functions  [27],
they  suffer  from  poor  performance  in  data  efficiency,  robust-
ness,  and  generalization.  A  long-standing  idea  for  improving
the performance and generalization is to incorporate the struc-
tures of the target task into the neural network architecture. In
this way, there is no need for the neural network to learn such
structures from data, which leads to a more efficient training,
and better generalization empirically [14], [21], [22], [28] and
provably [23].
As  discussed  above,  the  structures  of  radio  resource  man-
agement problems can be formulated as optimization problems
on  wireless  channel  graphs,  which  enjoy  the  permutation
equivariance  property.  In  machine  learning,  there  are  two
classes of neural networks that are able to exploit the permuta-
tion equivariance property, i.e., graph neural networks (GNNs)
[29]  and  Deep  Sets  [30].  Compared  with  Deep  Sets,  GNNs
not  only  respect  the  permutation  equivariance  property  but
can also model the interactions among the agents. In wireless
networks, the agents interact with each other through channels.
Thus,  GNNs  are  more  favorable  than  Deep  Sets  in  wireless
networks.  This  motivates  us  to  adopt  GNNs  to  solve  radio
resource management problems.
## B.  Message Passing Graph Neural Networks
In this subsection, we shall identify a family of GNNs for
radio resource management problems, which extend CNNs to
wireless channel graphs. In traditional machine learning tasks,
the data can typically be embedded in a Euclidean space, e.g.,
images. Recently, there is an increasing number of applications
generated from the non-Euclidean spaces that can be naturally
modeled  as  graphs,  e.g.,  point  cloud  [32]  and  combinatorial
problems  [25].  This  motivates  researchers  to  develop  GNNs
[29],  which  effectively  exploit  the  graph  structure.  GNNs
generalize  traditional  CNNs,  recurrent  neural  networks,  and
auto-encoders to the graph tasks. In wireless networks, while
the  agents  are  located  in  the  Euclidean  space,  channel  states
cannot  be  embedded  in  a  Euclidean  space.  Thus,  the  data  in
radio  resource  management  problems  is  also  non-Euclidean
and  neural  networks  operating  on  non-Euclidean  space  are
necessary  when  adopting  “learning  to  optimize”  approaches
in wireless networks.
As  a  background,  we  first  introduce  CNNs,  which  operate
on Euclidean data. Compared with MLPs, CNNs have shown
superior performance in image processing tasks. The motiva-
tion  for  CNNs  is  that  adjacent  pixels  are  meaningful  to  be
considered together in images [24]. Like MLPs, CNNs have a
layer-wise structure. In each layer, a 2D convolution is applied
to the input. Here we consider a simple CNN with a rectified
linear unit and without pooling. In the푘-th layer, for a pixel
located at¹푖 푗º, the update is
x
## ¹푘º
## 푖푗
## =RELU
## ©
## ­
## «
## ∑︁
## ¹푝푙º2N¹푖푗º
## W
## ¹푘º
## 푖 푝푗 푙
x
## ¹푘 1º
## 푝푙
## ª
## ®
## ¬
## (7)
wherex
## ¹0º
## 푖푗
denotes pixel¹푖 푗ºof the input image,x
## ¹푘º
## 푖푗
denotes
the  hidden  state  of  pixel¹푖 푗ºat  the푘-th  layer,  RELU¹푥º=
MAX¹0푥ºandW
## ¹푘º
## 
denotes  the  weight  matrix  in  the푘-th
layer, andN¹푖 푗ºdenotes the neighbor pixels of pixel¹푖 푗º.
Specifically, for a convolution kernel of size푁푁, we have
## N¹푖 푗º=
## 
## ¹푝푙º:j푝 푖j 
## 푁 1
## 2
## j푙 푗j 
## 푁 1
## 2
## 
## 
and a common choice of푁is3.
Despite  the  great  success  of  CNNs  in  computer  vision,
they cannot be applied to non-Euclidean data. In [31], CNNs
are  extended  to  graphs  from  a  spatial  perspective,  which  is
as efficient as CNNs, while enjoying performance guarantees
on  graph  isomorphism  test.  We  refer  to  this  architecture  as
thespatial  graph  convolutional  networks(SGNNs).  In  each
layer  of  a  CNN  (7),  each  pixel  aggregates  information  from
neighbor  pixels  and  then  updates  its  state.  As  an  analogy,  in
each  layer  of  a  SGNN,  each  node  updates  its  representation
by aggregating features from its neighbor nodes. Specifically,
the update rule of the푘-th layer at vertex푖in a SGNN is
x
## ¹푘º
## 푖
## =훼
## ¹푘º
## 
x
## ¹푘 1º
## 푖
##  휙
## ¹푘º
## n
x
## ¹푘 1º
## 푗
## :푗2N¹푖º
o
## (8)
wherex
## ¹0º
## 푖
## =Z
## ¹푖:º
is the input feature of node푖,x
## ¹푘º
## 푖
denotes
the  hidden  state  of  node푖at  the푘-th  layer,N¹푖ºdenotes
the  set  of  the  neighbors  of푖,휙
## ¹푘º
¹ºis  a  set  function  that
aggregates information from the node’s neighbors, and훼
## ¹푘º
## ¹º

## 6
## Convolution
## (k+1)-th
layer
k-  th
layer
(a)  An illustration of CNNs. In each layer, each pixel convolves itself and
neighbor pixels.
## AGGREGATE
## COMBINE
k-  th
layer
## (k+1)-th
layer
(b)  An illustration of SGNNs [31]. In each layer, each node aggregates from
neighbor nodes and combines itself’s hidden state.
Fig. 2.   Illustrations of CNN and SGNNs. CNN can be viewed as a special SGNNs on the grid graph.
is  a  function  that  combines  aggregated  information  with  its
own information. An illustration of the extension from CNNs
to  SGNNs  is  shown  in  Fig.  2.  Particularly,  SGNNs  include
spatial deep learning for wireless scheduling [10] as a special
case.
Despite  the  success  of  SGNNs  in  graph  problems,  it  is
difficult to directly apply SGNNs on radio resource allocation
problems as they cannot exploit the edge features. This means
that  they  cannot  incorporate  channel  states  in  wireless  net-
works. We modify the definition in (8) to exploit edge features
and will refer to it asmessage passing graph neural networks
(MPGNNs).  The  update  rule  for  the푘-th  layer  at  vertex푖in
an MPGNN is
x
## ¹푘º
## 푖
## =훼
## ¹푘º
## 
x
## ¹푘 1º
## 푖
##  휙
## ¹푘º
## nh
x
## ¹푘 1º
## 푗
## e
## 푗푖
i
## :푗2N¹푖º
o
## (9)
wheree
## 푗푖
## =퐴
## ¹푗푖:º
is the edge feature of the edge¹푗푖º. We
represent the output of a푆-layer MPGNN as
## X=
h
x
## ¹푆º
## 1
## x
## ¹푆º
j푉j
i
## 푇
## 2C
j푉j푛
## (10)
The  extension  from  SGNNs  to  MPGNNs  is  simple  but
crucial,  due  to  the  following  two  reasons.  First,  MPGNNs
respect  the  permutation  equivariance  property  in  Proposition
II.3.  Second,  MPGNNs  enjoy  theoretical  guarantees  in  radio
resource management problems (as discussed in Section IV).
These  two  properties  are  unique  for  MPGNNs  and  are  not
enjoyed by SGNNs.
C.  Key Properties of MPGNNs
MPGNNs  enjoy  properties  that  are  favorable  to  solving
large-scale radio resource management problems, as discussed
in the sequel.
a)  Permutation    equivariance:We    first    show    that
MPGNNs satisfy the permutation equivariance property.
Proposition  III.1.(Permutation  equivariance  in  MPGNNs)
Viewing the input output mapping of MPGNNs defined in (9)
asΦ:¹Z 퐴º ↦!XwhereZis  the  node  feature  matrix,
퐴is  the  adjacency  feature  tensor  andXis  the  output  of  an
MPGNN in (10), we have
## Φ¹¹휋 ★Z 휋 ★ 퐴ºº=휋 ★Φ¹¹Z 퐴ºº
for any permutation operator휋.
Remark.Please refer to Appendix B for a detailed proof.
The  permutation  equivariance  property  of  GNNs  improves
the generalization of the neural networks. It also reduces the
training  sample  complexity  and  training  time.  As  shown  in
Proposition  II.3,  the  radio  resource  management  problems
enjoy a permutation equivariant property. This means that the
near-optimal  solutions  to  a  permuted  problem  are  permuta-
tions  of  those  to  the  original  problem.  GNNs  well  respect
this  property  while  MLPs  and  CNNs  do  not.  If  GNNs  can
perform  well  with  a  specific  input,  the  good  generalization
is  guaranteed  with  the  permutation  of  this  input,  which  is
not  guaranteed  by  MLPs  or  CNNs.  Thus,  in  radio  resource
management  problems,  GNNs  enjoy  a  better  generalization
than  MLPs  and  CNNs.  In  contrast,  to  keep  the  input-output
mapping  in  MLPs  or  CNNs  permutation  equivariant,  data
argumentation is needed. In principle, for each training sample,
all its permutations should be put into the training dataset. This
leads to a higher training sample complexity and more training
time for MLPs and CNNs.
b)  Ability  to  generalize  to  different  problem  scales:In
MLPs,  the  input  or  output  size  must  be  the  same  during
training  and  testing.  Hence,  the  number  of  agents  in  the  test
dataset must be equal or less than that in the training dataset
[7].  This  means  that  MLP  based  methods  cannot  be  directly
applied  to  a  different  problem  size.  In  MPGNNs,  each  node
has  a  copy  of  two  sub  neural  networks,  i.e.,훼
## ¹푘º
## ¹ºand
## 휙
## ¹푘º
¹º, whose input-output dimensions are invariant with the
number of agents. Thus, we can train MPGNNs on small-scale
problems and apply them to large-scale problems.
c)  Fewer   training   samples:The   required   number   of
training  samples  for  MPGNNs  is  much  smaller  than  that
for  MLPs.  The  first  reason  is  training  sample  reusing.  Note
that  the  neural  network  at  each  node  is  identical.  For  each
training  sample,  each  node  receives  a  permuted  version  of  it
and processes it with훼
## ¹푘º
## ¹ºand휙
## ¹푘º
¹º. Thus, each training
sample is reused퐿times for trainingf훼
## ¹푘º
gandf휙
## ¹푘º
g, where
퐿is the number of nodes. Second, input and output dimensions
of the aggregation and combination functions in MPGNNs are
much smaller than the original problem, which allows the use
of much fewer parameters in neural networks.

## 7
d)  High  computational  efficiency:In  each  layer,  an  ag-
gregation  function  is  applied  to  all  the  edges  and  a  combi-
nation  function  is  applied  to  all  the  nodes.  Thus,  the  time
complexity for each layer isO¹j퐸j ̧j푉jºand the overall time
complexity  for  an퐿-layer  MPGNN  isO¹퐿¹j퐸j  ̧ j푉jºº.  The
time  complexity  growslinearlywith  the  number  of  agents
when  the  maximal  degree  of  the  graph  is  bounded.  Note
that  in  MPGNNs,  the  aggregation  function  and  combination
function on each node can be executed in parallel. When the
MPGNNs  are  fully  parallelized,  e.g.,  on  powerful  GPUs,  the
time  complexity  isO
## ¹
## 퐿퐷
## º
,  where퐷is  the  maximal  degree
of  the  graph.  This  is  aconstanttime  complexity  when  the
maximal degree of the graph is bounded. We will verify this
observation via simulations in Fig. 4.
D.  An Effective Implementation of MPGNNs
In this subsection, we propose an effective implementation
of MPGNNs for radio resource management problems, named,
thewireless  channel  graph  convolution  network(WCGCN),
which  is  able  to  effectively  incorporate  both  agent-related
features  and  channel-related  features.  The  design  space  for
MPGNNs  (9)  is  to  choose  the  set  aggregation  function휙¹º
and the combination function훼¹º.
As  general  set  functions  are  difficult  to  implement,  an
efficient implementation of휙¹ºwas proposed in [33], which
has the following form
## 휙¹f푥
## 1
## 푥
## 푛
gº=휓¹fℎ¹푥
## 1
## º ℎ¹푥
## 푛
## ºgº
where푥
## 푖
1푖푛are  the  elements  in  the  set,휓¹ºis  a
simple  function,  e.g.,  max  or  sum,  andℎ¹ºis  some  existing
neural  network  architecture,  e.g.,  linear  mappings  or  MLPs.
For훼¹ºandℎ¹º, linear mapping is adopted in popular GNN
architectures (e.g., GCN [34] and S2V [35]). Nevertheless, as
discussed in Section IV in [13], linear mappings have difficulty
handling continuous features, which is ubiquitous in wireless
networks  (e.g.,  CSI).  We  adopt  MLPs  as훼¹ºandℎ¹ºfor
their approximation ability [27]. MLP processing unit enables
WCGCN  to  exploit  complicated  agent-related  features  and
channel-related features in wireless networks.
For  the  aggregation  function휓¹º,  we  notice  that  the  fol-
lowing property holds if we use휓¹º=MAX¹º.
Theorem III.1.(Robustness to feature corruptions) [36] Sup-
poseu:X !R
## 푝
such  thatu=MAX
## 푥
## 푖
## 2푆
and푓=훾u.
## Then,
(a)8푆9C
## 푆
## N
## 푆
2X 푓¹푇º=푓¹푆ºifC
## 푆
## 푇 N
## 푆
## ;
(b)jC
## 푆
j 푝.
Theorem  III.1  states  that푓¹푆ºremains  the  same  up  to
corruptions of the input if all the features inC
## 푆
are preserved
andC
## 푆
only  contains  a  limited  number  of  features,  which
is  smaller  than푝.  By  specifying  it  to  problems  in  wireless
networks, the output of a layer remains unchanged even when
the CSI is heavily corrupted on some links. In other words, it
is robust to missing CSI.
We  next  specify  the  architecture  for  the  WCGCN,  which
aligns  with  traditional  optimization  algorithms.  First,  in  tra-
ditional  optimization  algorithms,  each  iteration  outputs  an
updated version of the optimization variables. In the WCGCN,
each  layer  outputs  an  updated  version  of  the  optimization
variables.  Second,  these  algorithms  are  often  time-invariant
systems,  e.g.,  gradient  descent,  WMMSE  [18],  and  FPlinQ
[37].  Thus,  we  share  weights  among  different  layers  of  the
WCGCN. The update of the푖-th node in the푘-th layer can be
rewritten as
y
## ¹푘º
## 푖
## =MLP2
## 
x
## ¹푘 1º
## 푖
## MAX
## 푗2N¹푖º
n
## MLP1
## 
x
## ¹푘 1º
## 푗
## e
## 푗푖
## o
## 
x
## ¹푘º
## 푖
## =훽
## 
y
## ¹푘º
## 푖
## 
## 
## (11)
where MLP1 and MLP2 are two different MLPs,훽is a differ-
entiable  normalization  function  that  depends  on  applications,
y
## ¹푘º
## 푖
denotes the output of MLP2 of the푖-th node in the푘-th
layer,x
## ¹푘º
## 푖
denotes the hidden state, andN¹푖ºdenotes the set
of neighbor nodes of node푖. For the power control problem,
we  constrain  the  power  between0and1,  and훽can  be  a
sigmoid  function,  i.e.,훽¹푥º=
## 1
## 1 ̧exp¹ 푥º
.  For  more  general
constraints,훽can be differentiable projection layers [38].
Besides  the  benign  properties  of  MPGNNs,  WCGCN  en-
joys  several  desirable  properties  for  solving  large-scale  radio
resource management problems. First, the WCGCN can effec-
tively  exploit  features  in  multi-antenna  systems  with  hetero-
geneous agents (e.g., channel states in multi-antenna systems
and users’ weights in weighted sum rate maximization). This
is  because  WCGCN  adopts  MLP  as  processing  units  instead
of  linear  mappings.  This  enables  it  to  solve  a  wider  class  of
radio  resource  management  tasks  than  existing  works  [10],
[13], [14] (e.g., beamforming problems and weighted sum rate
maximization).  Second,  it  is  robust  to  partial  and  imperfect
CSI as suggested in Theorem III.1.
## IV.  THEORETICALANALYSIS OFMPGNN-BASEDRADIO
## RESOURCEMANAGEMENT
In this section, we investigate performance and generaliza-
tion  of  MPGNNs.  We  first  prove  the  equivalence  between
MPGNNs  and  a  family  of  distributed  algorithms,  which  in-
clude  many  classic  algorithms  for  radio  resource  manage-
ment as special examples, e.g., WMMSE [18]. Based on this
observation,  we  analyze  the  performance  of  MPGNN-based
methods for weighted sum rate maximization problem.
## A.  Simplifications
To provide theoretical guarantees for “learning to optimize”
approaches for solving radio resource management problems,
it is critical to understand the performance and generalization
of neural network-based methods. Unfortunately, the training
and generalization of neural networks are sill open problems.
We  make  several  commonly  adopted  simplifications  to  make
the  performance  analysis  tractable.  First,  we  focus  on  the
MPGNN  class  instead  of  any  specific  neural  network  archi-
tecture such as GCNs. Following Lemma 5 and Corollary 6 in
[31],  we  can  design  an  MPGNN  with  MLP  processing  units
as powerful as the MPGNN class, and thus this simplification
well  serves  our  purpose.  Second,  we  target  at  proving  the
existence of an MPGNN with performance guarantee. Because

## 8
we train the neural network with a stochastic gradient descent
with limited training samples during the simulations, we may
not find the corresponding neural network parameters. While
this may leave some gap between the theory and practice, our
result is an important first step. These two simplifications have
been commonly adopted in the performance analysis of GNNs
## [31], [39], [40].
B.  Equivalence of MPGNNs and Distributed Optimization
Compared  with  the  neural  network-based  radio  resource
management,  optimization-based  radio  resource  management
has been well studied. Thus, it is desirable to make connections
between these two types of methods. In [39], the equivalence
between SGNNs in (8) and graph optimization algorithms was
proved. Based on this result, we shall establish the equivalence
between MPGNNs and a family of distributed radio resource
management algorithms.
We first give a brief introduction todistributed local algo-
rithms, following [41]. The maximal degree of the nodes in the
graph is assumed to be bounded. Distributed local algorithms
are  a  family  of  iterative  algorithms  in  a  multi-agent  system.
In each iteration, each agent sends messages to its neighbors,
receives  messages  from  its  neighbors,  and  updates  its  state
based on the received messages. The algorithm terminates after
a constant number of iterations.
We  focus  on  a  sub-class  of  distributed  local  algorithms,
titled,multiset broadcasting distributed local algorithms(MB-
DLA)  [41],  which  include  a  wide  range  of  radio  resource
management algorithms in wireless networks, e.g., DTP [42],
WMMSE  [18],  FPlinQ  [37],  and  first-order  methods  for  net-
work  utility  problems  [4].  Multiset  and  broadcasting  refer
to  the  way  for  receiving  and  sending  messages,  respectively.
## Denotex
## ¹푙º
## 푖
as the state of node푖at the푙-th iteration, and the
MB-DLA is shown in Algorithm 1.
Algorithm 1Multiset broadcasting distributed local algorithm
## [41]
1:  Initialize all internal statesx
## ¹0º
## 푘
## 8푘.
2:forcommunication round푡=1푇do
## 3:agent푘sendsℎ
## ¹푡º
## 1
## ¹x
## ¹푡 1º
## 푘
ºto all its edges,8푘
## 4:agent푘receives
n
m
## ¹푡º
## 푗푘
jm
## ¹푡º
## 푗푘
## =ℎ
## ¹푡º
## 2
## 
## ℎ
## ¹푡º
## 1
## ¹x
## ¹푡 1º
## 푘
## ºe
## 푗푘
## 
##  푗2 N¹푘º
o
from the edges,8푘
## 5:agent푘updatesitsinternalstatex
## ¹푡º
## 푘
## =
## 푔
## ¹푡º
## 2
## 
x
## ¹푡 1º
## 푘
## 푔
## ¹푡º
## 1
## n
m
## ¹푡º
## 푗푘
## :푗2 N¹푘º
o
## ,8푘.
6:end for
## 7:  Outputx
## ¹푇º
## 푘
## .
The equivalence between MPGNNs and MB-DLAs roots in
the similarity in their definitions. In each iteration of an MB-
DLA,  each  agent  aggregates  messages  from  neighbor  agents
and  updates  its  local  state.  In  each  layer  of  an  MPGNN,
each  node  aggregates  features  from  neighbor  nodes.  The
equivalence can be drawn if we view the agents as nodes in a
graph and messages as the features. The following proposition
states the equivalence of MPGNNs and MB-DLAs formally.
Theorem IV.1.Let MB-DLA(푇) denote the family of MB-DLA
with푇iterations  and  MPGNN(푇)  as  the  family  of  MPGNNs
with푇layers, then the following two conclusions hold.
1)  For  any  MPGNN(푇),  there  exists  a  distributed  local
algorithm  in  MB-DLA(푇)  that  solves  the  same  set  of
problems as MPGNN(푇).
2)  For   any   algorithm   in   MB-DLA(푇),   there   exists   an
MPGNN(푇) that solves the same set of problems as this
algorithm.
Remark.Please refer to Appendix C for a detailed proof.
The  equivalence  allows  us  to  analyze  the  performance  of
MPGNNs  by  studying  the  performance  of  MB-DLAs.  The
first  result  shows  that  MPGNNs  areat  mostas  powerful  as
MB-DLAs. The implication is that if we can prove that there
is  no  MB-DLA  capable  of  solving  a  specific  radio  resource
management problem, then MPGNNs cannot solve it. This can
be used to prove a performance upper bound of MPGNNs. The
second  result  shows  that  MPGNNs  areas  powerful  asMB-
DLAs  in  radio  resource  management  problems.  This  implies
that  if  we  are  able  to  identify  an  MB-DLA  that  solves  a
radio  resource  management  problem  well,  then  there  exists
an  MPGNN  performs  better  or  at  least  competitive.  The
generalization is also as good as the corresponding MB-DLA.
We shall give a specific example on sum rate maximization in
the next subsection.
C.  Performance and Generalization of MPGNNs
In  this  subsection,  we  use  the  tools  developed  in  the  last
subsection  to  analyze  the  performance  and  generalization  of
MPGNNs in the sum rate maximization problem. The analysis
is  built  on  the  observation  that  a  classic  algorithm  for  the
sum  rate  maximization  problem,  i.e.,  WMMSE,  is  an  MB-
DLA under some conditions, which is formally stated below.
We shall refer to the MB-DLA corresponding to WMMSE as
## WMMSE-DLA.
Proposition  IV.1.When the maximal number of interference
neighbors is bounded by some constant, then WMMSE with a
constant number of iterations is an MB-DLA.
Remark.When  the  problem  sizes  in  the  training  dataset  and
test  dataset  are  the  same,  we  can  always  assume  that  the
number of interference neighbors is a common constant. The
restriction of a constant number of interference neighbors only
influences the generalization. Please refer to Appendix D for
a detailed proof.
a)  Performance:Proposition  IV.1  shows  that  WMMSE
is an MB-DLA. Thus, when the problem sizes in the training
dataset and test dataset are the same, there exists an MPGNN
whose performance is as good as WMMSE. As the WMMSE
is  hand-crafted,  it  is  not  optimal  in  terms  of  the  number
of  iterations.  By  employing  a  unsupervised  loss  function,
we  expect  that  MPGNNs  can  learn  an  algorithm  which  has
fewer  iterations  and  may  possibly  enjoy  better  performance.
In  Fig.  3,  we  observe  that  a1-layer  MPGNN  outperforms
WMMSE  with10iterations  and  a2-layer  MPGNN  outper-
forms WMMSE with30iterations.
b)  Generalization:To avoid the excessive training cost, it
is desirable to first train a neural network on small-scale prob-
lems and then generalize it to large-scale ones. An intriguing

## 9
question  is  when  such  generalization  is  reliable.  Compared
with WMMSE, WMMSE-DLA has two constraints: Both the
number of iterations and the maximal number of interference
neighbors  should  be  bounded  by  some  constants.  As  agents
that  are  far  away  cause  little  interference,  the  number  of
interference  neighbors  can  be  assumed  to  be  fixed  when  the
user density is kept the same. As a result, the performance of
MPGNNs is stable when the user density in the test dataset is
the user density in the training dataset multiplied by a constant.
We will verify this by simulations in Table IV and Table VII.
## V.  SIMULATIONRESULTS
In  this  section,  we  provide  simulation  results  to  verify
the  effectiveness  of  the  proposed  neural  network  architec-
ture  for  three  applications.  The  first  application  is  sum  rate
maximization  in  a  Gaussian  interference  channel,  which  is  a
classic  application  for  deep  learning-based  methods.  We  use
this  application  to  compare  the  proposed  method  with  MLP-
based methods [9] and optimization-based methods [18]. The
second application is weighted sum rate maximization, and the
third application is beamformer design. The last two problems
cannot be solved by existing methods in [10], [13], [14].
For the neural network setting, we adopt a3-layer WCGCN,
implemented by Pytorch Geometric [33]. During the training,
the neural network takes channel states and users’ weights as
input  and  outputs  the  beamforming  vector  for  each  user.  We
apply the following loss function at the last layer of the neural
network.
## ℓ¹횯º= E

## 퐾
## ∑︁
## 푘=1
## 푤
## 푘
log
## 2

## 1 ̧
jh
## 퐻
## 푘푘
v
## 푘
## ¹횯ºj
## 2
## Í
## 퐾
## 푗≠푘
jh
## 퐻
## 푗푘
v
## 푗
## ¹횯ºj
## 2
## ̧휎
## 2
## 푘
## !!
## 
where횯denotes  the  weights  of  the  neural  network  and  the
expectation  is  taken  over  all  the  channel  realizations.  By
adopting  this  loss  function,  no  labels  are  required  and  thus
it is an unsupervised learning method. In the training stage, to
optimize  the  neural  network,  we  adopt  the  adam  optimizer
[43]  with  a  learning  rate  of0001.  In  the  test  stage,  the
input of the neural network consists of the channel states and
users’  weights  and  the  output  of  the  neural  network  is  the
beamforming vector. The SGD (adam) optimizer is not needed
in the test stage.
## A.  Sum Rate Maximization
We  first  consider  the  sum  rate  maximization  problem  in  a
single-antenna Gaussian interference channel. This problem is
a special case of (5) with푁
## 푡
## =1,ℎ
## 푗푘
CN¹01º8푗 푘, and
## 푤
## 푘
## =18푘.
We consider the following benchmarks for comparison.
WMMSE[18]: This is a classic optimization-based algo-
rithm for sum utility maximization in MIMO interfering
broadcast  channels.  We  run  WMMSE  for100iterations
with random initialization.
WMMSE  100  times:  For  each  channel  realization,  we
run  WMMSE  algorithm  for100times  and  take  the
best  one  as  the  performance.  This  is  often  used  as  an
performance upper bound.
Strongest:  We  find  a  fixed  proportion  of  pairs  with  the
largest  channel  gainjℎ
## 푖푖
j,  and  set  the  power  of  these
pairs as푃
max
while the power levels for remaining pairs
are set to0. This is a simple baseline algorithm without
any knowledge of interference links.
PCNet[9]: PCNet is an MLP based method particularly
designed  for  the  sum  rate  maximization  problem  with
single-antenna channels.
We  use10
## 4
training  samples  for  WCGCN  and10
## 7
train-
ing  samples  for  PCNet.  For  a  specific  parameter  setting  of
WCGCN  (11),  we  set  the  hidden  units  of  MLP1  in  (11)
asf53232g,  MLP2  asf35161g,  and훽¹ºas  sigmoid
function.
## 2
The performance of different methods is shown in
Table  I.  The  SNR  and  number  of  users  are  kept  the  same  in
the  training  and  test  dataset.  For  all  the  tables  shown  in  this
section,  the  entries  are  (weighted)  the  sum  rates  achieved  by
different  methods  normalized  by  the  sum  rate  of  WMMSE.
We  see  that  both  PCNet  and  WCGCN  achieve  near-optimal
performance when the problem scale is small. As the problem
scale  becomes  large,  the  performance  of  PCNet  approaches
Strongest.  This  shows  that  it  can  hardly  learn  any  valuable
information about interference links. Nevertheless, the perfor-
mance  of  WCGCN  is  stable  as  the  problem  size  increases.
Thus, GNNs are more favorable than MLPs for medium-scale
or large-scale problems.
## TABLE I
## AVERAGE SUM RATE UNDER EACH SETTING. THE RESULTS ARE
## NORMALIZED BY THE SUM  RATE OFWMMSE.
SNRLinksWCGCNPCNetStrongest
## WMMSE
## 100times
0dB
## 101000%989%871%1020%
## 30979%874%828%1013%
## 50971%797%806%1014%
10dB
## 101031%1018%744%1048%
## 301034%740%700%1050%
## 501025%670%689%1047%
We   further   compare   the   performance   of   WCGCN   and
WMMSE  with  different  numbers  of  iterations.  We  use  the
system  setting퐾=50,  SNR=10dB.  Both  WMMSE  and
WCGCN starts from the same initialization point. The results
are  shown  in  Fig.  3.  From  the  figure,  we  see  that  a1-layer
WCGCN  outperforms  WMMSE  with10iterations  and  a2-
layer WCGCN outperforms WMMSE with30iterations. This
indicates  that  by  adopting  the  unsupervised  loss  function,
WCGCN can learn a much better message-passing algorithm
than the handcrafted WMMSE.
## B.  Weighted Sum Rate Maximization
In this application, we consider퐾single-antenna transceiver
pairs within a퐴퐴area. The transmitters are randomly located
in the퐴퐴area while each receiver is uniformly distributed
within»푑
min
##  푑
max
¼from  the  corresponding  transmitter.  We
adopt  the  channel  model  from  [19]  and  use10000training
samples for each setting. To reduce the CSI training overhead,
## 2
The  performance  of  WCGCN  is  not  sensitive  to  the  number  of  hidden
units.

## 10
## 051015202530
Iterations (WMMSE)
## 1
## 2
## 3
## 4
## 5
## 6
## 7
## 8
## 9
Sum Rate (bits/s/Hz)
## WMMSE
1-layer WCGCN
2-layer WCGCN
Fig. 3.  A comparison between WCGCN and WMMSE with different numbers
of iterations.
we  assumeℎ
## 푗푘
is  available  to  WCGCN  only  if  the  distance
between transmitter푗and receiver푘is within500meters. To
provide a performance upper bound, global CSI is assumed to
be available to WMMSE. The weights for weighted sum rate
maximization,  i.e.,푤
## 푘
in  (5),  are  generated  from  a  uniform
distribution  in»01¼in  both  training  and  test  dataset.  For  a
specific parameter setting of WCGCN (11), we set the hidden
units  of  MLP1  asf53232g,  MLP2  asf35161g,  and훽¹º
as sigmoid function.
a)  Performance  comparison:We  first  test  the  perfor-
mance of WCGCN when the number of pairs is the same in
the training and test dataset. Specifically, we consider퐾=50
pairs in a1000m1000m region. We test the performance of
WCGCN with different values of푑
min
and푑
max
, as shown in
Table II. The entries in the table are the sum rates achieved by
different  methods.  We  observe  that  WCGCN  with  local  CSI
achieves  competitive  performance  to  WMMSE  with  global
## CSI.
## TABLE II
## AVERAGE SUM RATE PERFORMANCE OF50TRANSCEIVER PAIRS.
## ¹푑
min
##  푑
max
## º(2m,65m)(10m,50m)(30m,70m)(30m,30m)
## WCGCN978%975%965%968%
Next,  to  test  the  generalization  capability  of  the  proposed
method,  we  train  WCGCN  on  a  wireless  network  with  tens
of  users  and  test  it  on  wireless  networks  with  hundreds  or
thousands of users, as shown in the following two simulations.
b)  Generalization  to  larger  scales:We  first  train  the
WCGCN with50pairs in a1000m1000m region. We then
change  the  number  of  pairs  in  the  test  set  while  the  density
of users (i.e.,퐴
## 2
퐾) is fixed. The results are shown in Table
III.  It  can  be  observed  that  the  performance  is  stable  as  the
number  of  users  increases.  It  also  shows  that  WCGCN  can
well  generalize  to  larger  problem  scales,  which  is  consistent
with our analysis.
c)  Generalization  to  higher  densities:In  this  test,  we
first  train  the  WCGCN  with50pairs  in  a1000m1000m
## TABLE III
## GENERALIZATION TO LARGER  PROBLEM  SCALES BUT SAME DENSITY.
LinksSize (푚
## 2
## )¹푑
min
##  푑
max
## º
## (10m,50m)(30m,30m)
## 20020002000983%981%
## 40028282828989%982%
## 60034643464988%987%
## 80040004000989%986%
## 100047724772989%987%
region.  We  then  change  the  number  of  pairs  in  the  test  set
while fixing the area size. The results are shown in Table IV
and the performance loss compared with퐾=50is shown in
the bracket. The performance is stable up to a4-fold increase
in  the  density,  and  good  performance  is  achieved  even  when
there is a10-fold increase in the density.
## TABLE IV
## GENERALIZATION OVER DIFFERENT LINK DENSITIES. THE PERFORMANCE
## LOSS COMPARED TO퐾=50IS SHOWN  IN THE BRACKET.
LinksSize (푚
## 2
## )¹푑
min
##  푑
max
## º
## (10m,50m)(30m,30m)
## 100
## 10001000
## 976%( ̧01%)964%( 01%)
## 200970%( 05%)960%( 05%)
## 300959%( 16%)949%( 16%)
## 400956%( 19%)945%( 20%)
## 500953%( 22%)945%( 20%)
## C.  Beamformer Design
In   this   subsection,   we   consider   the   beamforming   for
sum  rate  maximization  in  (5).  Specifically,  we  consider퐾
transceiver pairs within a퐴퐴area, where the transmitters are
equipped with multiple antennas and each receiver is equipped
with a single antenna. The transmitters are generated uniformly
in  the  area  and  the  receivers  are  generated  uniformly  within
## »푑
min
##  푑
max
¼from the corresponding transmitters. We adopt the
channel model in [19] and use50000training samples for each
setting. The assumption of the available CSI for WCGCN and
WMMSE is the same as the previous subsection. In WCGCN,
a  complex  number  is  treated  as  two  real  numbers.  For  a
specific parameter setting of WCGCN (11), we set the hidden
units of MLP1 asf6푁
## 푡
6464g, MLP2 asf64 ̧4푁
## 푡
## 322푁
## 푡
g,
and훽¹xº=
x
max¹kxk
## 2
## 1º
## .
a)  Performance  comparison:We  first  test  the  perfor-
mance of WCGCN when the number of pairs in the training
dataset and the number of pairs in the test dataset are the same.
Specifically,  we  consider퐾=50pairs  in  a1000meters  by
1000meters  region  and  each  transmitter  is  equipped  with2
antennas. We test the performance of WCGCN with different
## 푑
min
and푑
max
. The results are shown in Table V. We observe
that WCGCN achieves comparable performance to WMMSE
with local CSI, demonstrating the applicability of the proposed
method to multi-antenna systems.
b)  Generalization  to  larger  scales:We  first  train  the
WCGCN with50pairs in a1000meters by1000meters region
with푁
## 푡
=2.  We  then  change  the  number  of  pairs  while  the
density of users (i.e.,퐴
## 2
퐾) is fixed. The results are shown in

## 11
## TABLE V
## AVERAGE SUM RATE PERFORMANCE OF50TRANSCEIVER PAIRS WITH
## 푁
## 푡
## =2. THE RESULTS ARE NORMALIZED BY THE SUM RATE OFWMMSE.
## ¹푑
min
##  푑
max
## º(2m,65m)(10m,50m)(30m,70m)(30m,30m)
## WCGCN971%960%941%962%
Table  VI.  The  performance  is  stable  as  the  number  of  users
increases, which is consistent with our theoretical analysis.
## TABLE VI
## GENERALIZATION TO LARGER PROBLEM  SCALES BUT SAME DENSITY.
LinksSize (푚
## 2
## )¹푑
min
##  푑
max
## º
## (2m,65m)(10m,50m)
## 20020002000973%968%
## 40028282828973%967%
## 60034643464972%965%
## 80040004000972%965%
## 100047724772972%964%
c)  Generalization  to  larger  densities:We  first  train  the
WCGCN  with50pairs  on  a1000meters  by1000meters
region with푁
## 푡
=2. We then change the number of pairs while
fix the area size. The results are shown in Table VII and the
performance loss is shown in the bracket. The performance is
stable  up  to  a2-fold  increase  in  the  density  and  satisfactory
performance is achieved up to a4-fold increase in the density.
The performance deteriorates when the density grows, which
indicates that extra training is needed when the density in the
test dataset is much larger than that of the training dataset.
## TABLE VII
## GENERALIZATION OVER DIFFERENT LINK DENSITIES. THE PERFORMANCE
## LOSS COMPARED TO퐾=50IS SHOWN  IN THE BRACKET.
LinksSize (푚
## 2
## )¹푑
min
##  푑
max
## º
## (10m,50m)(30m,30m)
## 100
## 10001000
## 970%( 01%)957%( 03%)
## 200958%( 13%)944%( 16%)
## 300945%( 26%)930%( 30%)
## 400925%( 46%)920%( 40%)
## 500914%( 57%)907%( 53%)
d)  Computation time comparison:This test compares the
running time of different methods for different problem scales.
We  run  “WCGCN  GPU”  on  GeForce  GTX  1080Ti  while
the  other  methods  on  Intel(R)  Xeon(R)  CPU  E5-2643  v4  @
3.40GHz. The implementation of neural networks exploits the
parallel  computation  of  GPU  while  WMMSE  is  not  able  to
do  so  due  to  its  sequential  computation  flows.  The  running
time  is  averaged  over50problem  instances  and  shown  in
Fig. 4. The speedup compared with WMMSE becomes large
as  the  problem  scale  increases.  This  benefits  from  the  low
computational complexity of WCGCN. As shown in the figure,
the computational complexity of WCGCN CPU is linear and
WCGCN  GPU  is  nearly  a  constant,  which  is  consistent  with
our analysis in Section III-C. Remarkably, WCGCN is able to
solve the problem with1000users within6milliseconds.
## 100200500100020005000
User number
## 10
## -3
## 10
## -2
## 10
## -1
## 10
## 0
## 10
## 1
## 10
## 2
## 10
## 3
Computation time (seconds)
## WMMSE
## WCGCN CPU
## WCGCN GPU
Fig. 4.   Computation time comparison of different methods.
## VI.  CONCLUSIONS
In this paper, we developed a scalable neural network archi-
tecture  based  on  GNNs  to  solve  radio  resource  management
problems. In contrast to existing learning based methods, we
focused  on  the  neural  architecture  design  to  meet  the  key
performance  requirements,  including  low  training  cost,  high
computational  efficiency,  and  good  generalization.  Moreover,
we  theoretically  connected  learning  based  methods  and  opti-
mization based methods, which casts light on the performance
guarantee of learning to optimize approaches. We believe that
this  investigation  will  lead  to  profound  implications  in  both
theoretical  and  practical  aspects.  As  for  future  directions,  it
will  be  interesting  to  investigate  the  distributed  deployment
of  MPGNNs  for  radio  resource  management  in  wireless  net-
works,  and  extend  our  theoretical  results  to  more  general
application scenarios.
## APPENDIXA
## PROOF OFPROPOSITIONII.2
Following Proposition II.1, we have
## 푔¹횪Aº=푔¹휋 ★횪 휋 ★Aº  푄¹횪Aº=푄¹휋 ★횪 휋 ★Aº
## (12)
for  any  variable횪,  adjacency  matrixA,  and  permutation
matrixP.
For any횪2 R
## 훼
## 푔
, we have
## 푔¹휋 ★횪 휋 ★Aº=푔¹횪Aº 훼
## 푄¹휋 ★횪 휋 ★Aº=푄¹횪Aº 0(13)
Combining (12) and (13), we have
퐹¹휋 ★Aº=f횪j푔¹횪 휋 ★Aº 훼푄¹횪 휋 ★Aº 0g
=f휋 ★횪j푔¹휋 ★횪 휋 ★Aº 훼푄¹휋 ★횪 휋 ★Aº 0g
=f휋 ★횪j푔¹횪Aº 훼푄¹횪Aº 0g
## =f휋 ★횪j횪2 R
## 훼
## 푔
g

## 12
## APPENDIXB
## PROOF OFPROPOSITIONIII.1
In the original graph, denote the input feature of node푖as
x
## ¹0º
## 푖
, the edge feature of edge¹푗푖ºase
## 푗푖
, and the output of
the푘-th layer of node푖asx
## ¹푘º
## 푖
. In the permuted graph, denote
the  input  feature  of  node푖asˆx
## ¹0º
## 푖
,  the  edge  feature  of  edge
## ¹푗푖ºasˆe
## 푗푖
,  and  the  output  of  the푘-th  layer  for  node푖as
## ˆx
## ¹푘º
## 푖
. Due to the permutation relationship, we have
## ˆe
## 휋¹푗º휋¹푖º
## =e
## 푗푖
## ˆx
## ¹0º
## 휋¹푖º
## =x
## ¹0º
## 푖
## 
N¹휋¹푖ºº=f휋¹푗º 푗2N¹푖ºg
## (14)
For  any  fixed휋and푛,  we  provex
## ¹푛º
## 푖
## =ˆx
## ¹푛º
## 휋¹푖º
## 8푖by
induction. 1) The base case of푛=0follows (14).
## 2) Assumex
## ¹푠 1º
## 푖
## =ˆx
## ¹푠 1º
## 휋¹푖º
## 8푖when푛=푠 1. Show푛=푠
holds: In the푠-th layer, the following update rule is applied
x
## ¹푠º
## 푖
## =훼
## ¹푠º
## 
x
## ¹푠 1º
## 푖
##  휙
## ¹푠º
nh
x
## ¹푠 1º
## 푗
## e
## 푗푖
i
## :푗2N¹푖º
o
## 
## ˆx
## ¹푠º
## 휋¹푖º
## =훼
## ¹푠º
## 
## ˆx
## ¹푠 1º
## 휋¹푖º
##  휙
## ¹푠º
nh
## ˆx
## ¹푠 1º
## 푗
## ˆe
## 푗휋¹푖º
i
## :푗2N¹휋¹푖ºº
o
## 
## (15)
Following (14), (15) and the induction hypothesis, we have
## ˆe
## 휋¹푗º휋¹푖º
## =e
## 푗푖
## ˆx
## ¹푠 1º
## 휋¹푖º
## =x
## ¹푠 1º
## 푖
## 
N¹휋¹푖ºº=f휋¹푗º 푗2N¹푖ºg
## (16)
Plugging (16) into (15), we havex
## ¹푠º
## 푖
## =ˆx
## ¹푠º
## 휋¹푖º
. Thus, for an
푆-layer MPGNN, the output satisfies
x
## ¹푆º
## 푖
## =ˆx
## ¹푆º
## 휋¹푖º
## (17)
The   output   matrix   of   the   original   graph   isX=
## »x
## 1
## x
j푉j
## ¼
## 푇
and the output matrix of the permuted graph
is
## ˆ
## X=»ˆx
## 1
## ˆx
j푉j
## ¼
## 푇
. ThusX
## ¹푖:º
## =
## ˆ
## X
## ¹휋¹푖º:º
and we have
## Φ¹¹휋 ★Z 휋 ★ 퐴ºº=
## ˆ
## X=휋 ★X=휋 ★Φ¹¹Z 퐴ºº
## APPENDIXC
## PROOF OFTHEOREMIV.1
In  MB-DLAs,  the  maximal  degree  of  nodes  should  be
bounded by some constant, denoted byΔ. The total number of
iterations of MB-DLA and the number of layers of MPGNN
denoted by푆. The update of MB-DLA at the푡-th iteration can
be written as
## ˆm
## ¹푡º
## 푖푗
## =ℎ
## ¹푡º
## 2
## 
## ℎ
## ¹푡º
## 1
## ¹ˆx
## ¹푡 1º
## 푖
## ºe
## 푖푗
## 
## 
## ˆx
## ¹푡º
## 푖
## =푔
## ¹푡º
## 2
## 
## ˆx
## ¹푡 1º
## 푖
## 푔
## ¹푡º
## 1
## n
## ˆm
## ¹푡º
## 푗푖
## :푗2N¹푖º
o
## (18)
The update of an MPGNN at the푘-layer can be written as
x
## ¹푘º
## 푖
## =훼
## ¹푘º
## 
x
## ¹푘 1º
## 푖
##  휙
## ¹푘º
nh
x
## ¹푘 1º
## 푗
## e
## 푗푖
i
## :푗2N¹푖º
o
## (19)
1)  We  first  show  that  the  inference  stage  of  an  MPGNN
can  be  viewed  as  an  MB-DLA,  i.e.,  for  all0푠푆and
f훼
## ¹푘º
##  휙
## ¹푘º
g
## 1푘푠
, there existsfℎ
## ¹푡º
## 2
##  ℎ
## ¹푡º
## 1
## 푔
## ¹푡º
## 2
## 푔
## ¹푡º
## 1
g
## 1푡푠
such
thatˆx
## ¹푠º
## 푖
## =x
## ¹푠º
## 푖
.  We  prove  it  by  induction.  The  base  case
## ˆx
## ¹0º
## 푖
## =x
## ¹0º
## 푖
holds because bothˆx
## ¹0º
## 푖
andx
## ¹0º
## 푖
are node features
of the same node. We then assumeˆx
## ¹푛º
## 푖
## =x
## ¹푛º
## 푖
when푛=푠 1.
When푛=푠, we construct
y
## 푖
## =ℎ
## ¹푠º
## 1
## ¹ˆx
## ¹푠 1º
## 푖
## º=ˆx
## ¹푠 1º
## 푖
##  ℎ
## ¹푠º
## 2
##  
y
## 푖
## e
## 푖푗
## 
## =»y
## 푖
## e
## 푖푗
## ¼
and thus
## ˆm
## ¹푠º
## 푖푗
## =
h
x
## ¹푠 1º
## 푗
## e
## 푗푖
i
## 
## Let푔
## ¹푠º
## 2
## =훼
## ¹푠º
and푔
## ¹푠º
## 1
## =휙
## ¹푠º
, we haveˆx
## ¹푠º
## 푖
## =x
## ¹푠º
## 푖
## .
2)  We  then  show  that  an  MB-DLA  can  be  viewed  as  an
MPGNN, i.e., for all0푠푆andfℎ
## ¹푡º
## 2
##  ℎ
## ¹푡º
## 1
## 푔
## ¹푡º
## 2
## 푔
## ¹푡º
## 1
g
## 1푡푠
## ,
there existsf훼
## ¹푘º
##  휙
## ¹푘º
g
## 1푘푠
, such thatˆx
## ¹푠º
## 푖
## =x
## ¹푠º
## 푖
. We prove
it by induction. The base caseˆx
## ¹0º
## 푖
## =x
## ¹0º
## 푖
holds because both
## ˆx
## ¹0º
## 푖
andx
## ¹0º
## 푖
are  node  features  of  the  same  node.  We  then
assumeˆx
## ¹푛º
## 푖
## =x
## ¹푛º
## 푖
when푛=푠 1.  We  first  define  some
notations.  For  a  set  of  vectorsZ=fz
## 1
## z
## Δ
g,  wherez
## 푖
## 2
## C
## 푛
, we define the order of variables in the set by the order of
real part of its first coordinate. Let휏
## 푖
¹Zº1푖Δdenote the
function that selects the푖-th element in a multisetZ. Denote
y
## 푗푖
## =
h
x
## ¹푠 1º
## 푗
## e
## 푗푖
i
## ,Y
## 푖
## =fy
## 1푖
## y
## Δ푖
gand define휒
## 1
## :x↦!
x
## ¹1:푑
## 1
## º
## ,휒
## 2
## :x↦!x
## ¹푑
## 1
## ̧1:푑
## 2
## º
. We construct
## 휙
## ¹푠º
## ¹Y
## 푖
## º=푔
## ¹푠º
## 2
## ¹fℎ
## 2
## ¹
## ℎ
## 1
## ¹휒
## 1
## ¹휏
## 1
## ¹Y
## 푖
## ººº 휒
## 2
## ¹휏
## 1
## ¹Y
## 푖
## ºº
## º
## 
##  ℎ
## 2
## ¹
## ℎ
## 1
## ¹휒
## 1
## ¹휏
## Δ
## ¹Y
## 푖
## ººº 휒
## 2
## ¹휏
## Δ
## ¹Y
## 푖
## ºº
## º
gº
and훼
## ¹푠º
## =푔
## ¹푠º
## 1
, we then obtainx
## ¹푠º
## 푖
## =ˆx
## ¹푠º
## 푖
## .
## APPENDIXD
## PROOF OFPROPOSITIONIV.1
Here,  we  consider  WMMSE  [18]  in  the  original  paper’s
setting,  which  includes  (5)  as  a  special  case.  The  WMMSE
algorithm  considers  a퐾cell  interfering  broadcast  channel
where base station (BS)푘serves퐼
## 푘
users. DenoteH
## 푖
## 푘
## 푗
as the
channel from base station푗to user푖
## 푘
## ,V
## 푖
## 푘
as the beamformer
that BS푘uses to transmit symbols to user푖
## 푘
## ,푤
## 푖
## 푘
as the weight
of  user푖
## 푘
,  and휎
## 2
## 푖
## 푘
as  the  variance  of  noise  for  user푖
## 푘
## .  The
problem formulation is
maximize
## V
## 퐾
## ∑︁
## 푘=1
## 퐼
## 푘
## ∑︁
## 푖=1
## 푤
## 푖
## 푘
logdet¹I ̧H
## 푖
## 푘
## 푘
## V
## 푖
## 푘
## V
## 퐻
## 푖
## 푘
## H
## 퐻
## 푖
## 푘
## 푘
## ©
## ­
## «
## ∑︁
## ¹푙푗º≠¹푖푘º
## H
## 푖
## 푘
## 푗
## V
## 푙
## 푗
## V
## 퐻
## 푙
## 푗
## H
## 퐻
## 푖
## 푘
## 푗
## ̧휎
## 2
## 푖
## 푘
## I
## ª
## ®
## ¬
##  1
## º
subject toTr¹V
## 푖
## 푘
## V
## 퐻
## 푖
## 푘
## º 푃
max
## 8푘
The WMMSE algorithm is shown in Algorithm 2. We first
model this system as a graph. We treat the푖
## 푘
-th user as the푖
## 푘
## -
th node in the graph. The node features are»푤
## 푖
## 푘
## 휎
## 푖
## 푘
## H
## 푖
## 푘
## 푘
## ¼.
The  internal  state  of  node푖
## 푘
at  the¹푝 1º-th  iteration  is
## »U
## ¹푝 1º
## 푖
## 푘
## W
## ¹푝 1º
## 푖
## 푘
## V
## ¹푝 1º
## 푖
## 푘
## 푤
## 푖
## 푘
## 휎
## 푖
## 푘
## H
## 푖
## 푘
## 푘
¼. An edge is drawn
from  the푙
## 푗
-th  node  to  the푖
## 푘
-th  node  for  all푙if  there  is  an
interference link between the푗-th BS and the푖
## 푘
-th user. The
edge feature of the edge¹푙
## 푗
## 푖
## 푘
## ºise
## 푙
## 푗
## 푖
## 푘
## =»H
## 푖
## 푘
## 푗
## H
## 푙
## 푗
## 푘
## ¼.
We show that a WMMSE algorithm with푇iterations is an
MB-DLA  withat  most2푇iterations.  In  the  corresponding
MB-DLA,   we   update   the   variablesU
## 푖
## 푘
andW
## 푖
## 푘
at   the
odd  iterations  while  updating  the  variableV
## 푖
## 푘
at  the  even
iterations.  Specifically,  at  the푝-th  iteration  with푝being  an
odd number, the푙
## 푗
-th node broadcasts its stateV
## ¹푝 1º
## 푙
## 푗
along

## 13
its edges. The edge¹푙
## 푗
## 푖
## 푘
ºprocesses the message by forming
m
## 푙
## 푗
## 푖
## 푘
## =H
## 푖
## 푘
## 푗
## V
## ¹푝 1º
## 푙
## 푗
## V
## ¹푝 1º퐻
## 푙
## 푗
## H
## 퐻
## 푖
## 푘
## 푗
and the node푖
## 푘
receives
the  message  setfm
## 푙
## 푗
## 푖
## 푘
8푙 푗g.  The  agent푖
## 푘
first  sums  over
the messagesM
## 푖
## 푘
## =
## Í
## 푙푗
m
## 푙
## 푗
## 푖
## 푘
. Then the푖
## 푘
-th node updates
its  internal  state  asU
## ¹푝º
## 푖
## 푘
## =¹M
## 푖
## 푘
## ̧휎
## 2
## 푖
## 푘
## Iº
##  1
## H
## 푖
## 푘
## 푘
## V
## ¹푝 1º
## 푖
## 푘
and
## W
## ¹푝º
## 푖
## 푘
## =
## 
## I U
## ¹푝º퐻
## 푖
## 푘
## H
## 푖
## 푘
## 푘
## V
## ¹푝 1º
## 푖
## 푘
## 
##  1
. Specifically, at the푝-th
layer, we construct
x
## ¹푝 1º
## 푙
## 푗
## =»U
## ¹푝 1º
## 푙
## 푗
## W
## ¹푝 1º
## 푙
## 푗
## V
## ¹푝 1º
## 푙
## 푗
## 푤
## 푙
## 푗
## 휎
## 푖
## 푘
## H
## 푙
## 푗
## 푗
## ¼
e
## 푙
## 푗
## 푖
## 푘
## =»H
## 푖
## 푘
## 푗
## H
## 푙
## 푗
## 푘
## ¼
y
## 푖
## 푘
## =ℎ
## ¹푝º
## 1
## 
x
## ¹푝 1º
## 푖
## 푘
## 
## =x
## ¹푝 1º
## 푖
## 푘
## 
m
## 푙
## 푗
## 푖
## 푘
## =ℎ
## ¹푝º
## 2
## 
y
## 푖
## 푘
## e
## 푙
## 푗
## 푖
## 푘
## 
## =H
## 푖
## 푘
## 푗
## V
## ¹푝 1º
## 푙
## 푗
## V
## ¹푝 1º퐻
## 푙
## 푗
## H
## 퐻
## 푖
## 푘
## 푗
## 
## M
## 푖
## 푘
## =푔
## ¹푝º
## 1
## ¹fm
## 푙
## 푗
## 푖
## 푘
## 8푙 푗gº=
## ∑︁
## 푙푗
m
## 푙
## 푗
## 푖
## 푘
## 
## U
## ¹푝º
## 푖
## 푘
## =¹M
## 푖
## 푘
## ̧휎
## 2
## 푖
## 푘
## Iº
##  1
## H
## 푖
## 푘
## 푘
## V
## ¹푝 1º
## 푖
## 푘
## 
## W
## ¹푝º
## 푖
## 푘
## =
## 
## I U
## ¹푝º퐻
## 푖
## 푘
## H
## 푖
## 푘
## 푘
## V
## ¹푝 1º
## 푖
## 푘
## 
##  1
## 
x
## ¹푝º
## 푖
## 푘
## =푔
## ¹푝º
## 2
## ¹x
## ¹푝 1º
## 푖
## 푘
## M
## 푖
## 푘
## =»U
## ¹푝º
## 푖
## 푘
## W
## ¹푝º
## 푖
## 푘
## V
## ¹푝 1º
## 푖
## 푘
## 푤
## 푖
## 푘
## 휎
## 푖
## 푘
## H
## 푖
## 푘
## 푘
## ¼
At  the푝-th  iteration  where푝is  even,  the푙
## 푗
-th  node
broadcasts  its  state»V
## ¹푝 1º
## 푙
## 푗
## W
## ¹푝 1º
## 푙
## 푗
¼along  its  edges.  The
edge¹푙
## 푗
## 푖
## 푘
ºprocesses  the  message  by  formingm
## 푙
## 푗
## 푖
## 푘
## =
## H
## 퐻
## 푙
## 푗
## 푘
## U
## ¹푝 1º
## 푙
## 푗
## W
## ¹푝 1º
## 푙
## 푗
## U
## ¹푝 1º퐻
## 푙
## 푗
## H
## 푙
## 푗
## 푘
## .   Node푖
## 푘
receives   the
message  setfm
## 푙
## 푗
## 푖
## 푘
8푙 푗g.  The  agent푖
## 푘
first  sums  over  the
messagesM
## 푖
## 푘
## =
## Í
## 푙푗
m
## 푙
## 푗
## 푖
## 푘
. Then the푖
## 푘
-th node updates its
internal state as
## V
## ¹푝º
## 푖
## 푘
## =푤
## 푖
## 푘
## 
## M
## 푖
## 푘
## ̧휇
## 
## 푖
## 푘
## I
## 
##  1
## H
## 퐻
## 푖
## 푘
## 푘
## U
## ¹푝 1º
## 푖
## 푘
## W
## ¹푝 1º
## 푖
## 푘
## .   Specifi-
cally, we construct
x
## ¹푝 1º
## 푙
## 푗
## =»U
## ¹푝 1º
## 푙
## 푗
## W
## ¹푝 1º
## 푙
## 푗
## V
## ¹푝 1º
## 푙
## 푗
## 푤
## 푙
## 푗
## 휎
## 푖
## 푘
## H
## 푙
## 푗
## 푗
## ¼
e
## 푙
## 푗
## 푖
## 푘
## =»H
## 푖
## 푘
## 푗
## H
## 푙
## 푗
## 푘
## ¼
y
## 푖
## 푘
## =ℎ
## ¹푝 1º
## 1
## 
x
## ¹푝 1º
## 푖
## 푘
## 
## =x
## ¹푝 1º
## 푖
## 푘
## 
m
## 푙
## 푗
## 푖
## 푘
## =ℎ
## ¹푝 1º
## 2
## 
y
## 푖
## 푘
## e
## 푙
## 푗
## 푖
## 푘
## 
## =푤
## 푙
## 푗
## H
## 퐻
## 푙
## 푗
## 푘
## U
## ¹푝 1º
## 푙
## 푗
## W
## ¹푝 1º
## 푙
## 푗
## U
## ¹푝 1º퐻
## 푙
## 푗
## H
## 푙
## 푗
## 푘
## 
## M
## 푖
## 푘
## =푔
## ¹푝º
## 1
## ¹fm
## 푙
## 푗
## 푖
## 푘
## 8푙 푗gº=
## ∑︁
## 푙푗
m
## 푙
## 푗
## 푖
## 푘
## 
## ˆ
## V
## 푖
## 푘
## ¹휇
## 푖
## 푘
## º=푤
## 푖
## 푘
##  
## M
## 푖
## 푘
## ̧휇
## 푖
## 푘
## I
## 
##  1
## H
## 퐻
## 푖
## 푘
## 푘
## U
## ¹푝 1º
## 푖
## 푘
## W
## ¹푝 1º
## 푖
## 푘
## 
## 휇
## 
## 푖
## 푘
## =argmin
## 휇
## 푖
## 푘
0Tr¹
## ˆ
## V
## 퐻
## 푖
## 푘
## ˆ
## V
## 푖
## 푘
## º푃
max
## 휇
## 푖
## 푘
## 
## V
## ¹푝º
## 푖
## 푘
## =푤
## 푖
## 푘
## 
## M
## 푖
## 푘
## ̧휇
## 
## 푖
## 푘
## I
## 
##  1
## H
## 퐻
## 푖
## 푘
## 푘
## U
## ¹푝 1º
## 푖
## 푘
## W
## ¹푝 1º
## 푖
## 푘
## 
x
## ¹푝º
## 푖
## =푔
## ¹푝º
## 1
## ¹x
## ¹푝 1º
## 푖
## 푘
## M
## 푖
## 푘
## º
## =»U
## ¹푝 1º
## 푖
## 푘
## W
## ¹푝 1º
## 푖
## 푘
## V
## ¹푝º
## 푖
## 푘
## 푤
## 푖
## 푘
## 휎
## 푖
## 푘
## H
## 푖
## 푘
## 푘
## ¼
This completes the proof for Proposition IV.1.
## ACKNOWLEDGMENTS
The authors would like to thank anonymous reviewers and
the editors for their constructive comments.
Algorithm  2WMMSE Algorithm [18]
1:InitializeV
## 푖
## 푘
## .
## 2:for푡=0푇do
## 3:U
## 푖
## 푘

## 
## Í
## ¹푙푗º
## H
## 푖
## 푘
## 푗
## V
## 푙
## 푗
## V
## 퐻
## 푙
## 푗
## H
## 퐻
## 푖
## 푘
## 푗
## ̧휎
## 2
## 푖
## 푘
## I
## 
##  1
## H
## 푖
## 푘
## 푘
## V
## 푖
## 푘
## 4:W
## 푖
## 푘

## 
## I U
## 퐻
## 푖
## 푘
## H
## 푖
## 푘
## 푘
## V
## 푖
## 푘
## 
##  1
## 5:V
## 푖
## 푘
## 푤
## 푖
## 푘
## 
## Í
## 푙푗
## 푤
## 푙
## 푗
## H
## 퐻
## 푙
## 푗
## 푘
## U
## 푙
## 푗
## W
## 푙
## 푗
## U
## 퐻
## 푙
## 푗
## H
## 푙
## 푗
## 푘
## ̧휇
## 
## 푖
## 푘
## I
## 
##  1
## H
## 퐻
## 푖
## 푘
## 푘
## U
## 푖
## 푘
## W
## 푖
## 푘
6:end for
7:OutputV
## 푖
## 푘
## .
## REFERENCES
[1]  Y. Shen, Y. Shi, J. Zhang, and K. B. Letaief, “A graph neural network
approach  for  scalable  wireless  power  control,”  inProc.  IEEE  Global
Commun. Conf. (GLOBECOM’19) Workshops, Waikoloa, HI, USA, Dec.
## 2019.
[2]  M.  Chiang,  P.  Hande,  and  T.  Lan,  “Power  control  in  wireless  cellular
networks,”Found. Trends Networking, vol. 2, no. 4, pp. 381–533, 2008.
[3]  E. Björnson, M. Bengtsson, and B. Ottersten, “Optimal multiuser trans-
mit beamforming: A difficult problem with a simple solution structure,”
IEEE Signal Process. Mag., vol. 31, no. 4, pp. 142–148, 2014.
[4]  Y.  Shi,  J.  Zhang,  B.  O’Donoghue,  and  K.  B.  Letaief,  “Large-scale
convex  optimization  for  dense  wireless  cooperative  networks,”IEEE
Trans. Signal Process., vol. 63, pp. 4729–4743, Sept. 2015.
[5]  Y. Shi, J. Zhang, K. B. Letaief, B. Bai, and W. Chen, “Large-scale convex
optimization  for  ultra-dense  cloud-RAN,”IEEE  Wireless  Commun.,
vol. 22, pp. 84–91, Jun. 2015.
[6]  I. Goodfellow, Y. Bengio, A. Courville, and Y. Bengio,Deep learning.
MIT press Cambridge, 2016.
[7]  H.  Sun,  X.  Chen,  Q.  Shi,  M.  Hong,  X.  Fu,  and  N.  D.  Sidiropoulos,
“Learning  to  optimize:  Training  deep  neural  networks  for  interference
management,”IEEE  Trans.  Signal  Process.,  vol.  66,  pp.  5438  –  5453,
## Oct. 2018.
[8]  W.  Lee,  M.  Kim,  and  D.  Cho,  “Deep  power  control:  Transmit  power
control scheme based on convolutional neural network,”IEEE Commun.
Lett., vol. 22, pp. 1276–1279, Apr. 2018.
[9]  F. Liang, C. Shen, W. Yu, and F. Wu, “Towards optimal power control
via ensembling deep neural networks,”IEEE Trans. Commun., vol. 68,
no. 3, pp. 1760–1776, 2020.
[10]  W.  Cui,  K.  Shen,  and  W.  Yu,  “Spatial  deep  learning  for  wireless
scheduling,”IEEE J. Sel. Areas Commun., vol. 37, Jun. 2019.
[11]  Y.  Shen,  Y.  Shi,  J.  Zhang,  and  K.  B.  Letaief,  “LORM:  Learning
to  optimize  for  resource  management  in  wireless  networks  with  few
training  samples,”IEEE  Trans.  Wireless  Commun.,  vol.  19,  no.  1,
pp. 665–679, 2020.
[12]  W.  Xia,  G.  Zheng,  Y.  Zhu,  J.  Zhang,  J.  Wang,  and  A.  P.  Petropulu,
“A deep learning framework for optimization of MISO downlink beam-
forming,”IEEE Trans. Commun., vol. 68, no. 3, pp. 1866–1880, 2020.
[13]  M.  Lee,  G.  Yu,  and  G.  Y.  Li,  “Graph  embedding  based  wireless  link
scheduling with few training samples,”arXiv preprint arXiv:1906.02871,
## 2019.
[14]  M.  Eisen  and  A.  Ribeiro,  “Optimal  wireless  resource  allocation  with
random  edge  graph  neural  networks,”IEEE  Trans.  Signal  Process.,
vol. 68, pp. 2977–2991, 2020.
[15]  J.  Dong,  J.  Zhang,  Y.  Shi,  and  J.  H.  Wang,  “Faster  activity  and  data
detection  in  massive  random  access:  A  multi-armed  bandit  approach,”
arXiv preprint arXiv:2001.10237, 2020.
[16]  Y.  Bengio,  A.  Lodi,  and  A.  Prouvost,  “Machine  learning  for  combi-
natorial optimization: a methodological tour d’horizon,”arXiv preprint
arXiv:1811.06128, 2018.
[17]  L.  Liang,  H.  Ye,  G.  Yu,  and  G.  Y.  Li,  “Deep-learning-based  wireless
resource allocation with application to vehicular networks,”Proc. IEEE,
## 2019.
[18]  Q.  Shi,  M.  Razaviyayn,  Z.  Luo,  and  C.  He,  “An  iteratively  weighted
MMSE  approach  to  distributed  sum-utility  maximization  for  a  mimo
interfering  broadcast  channel,”IEEE  Trans.  Signal  Process.,  vol.  59,
pp. 4331–4340, Sept. 2011.
[19]  Y.  Shi,  J.  Zhang,  and  K.  B.  Letaief,  “Group  sparse  beamforming  for
green cloud-RAN,”IEEE Trans. Wireless Commun., vol. 13, pp. 2809–
## 2823, May 2014.
[20]  Y. Shi, J. Zhang, W. Chen, and K. B. Letaief, “Enhanced group sparse
beamforming for green cloud-RAN: A random matrix approach,”IEEE
Trans. Wireless Commun., vol. 17, pp. 2511–2524, Apr. 2018.

## 14
[21]  C.  Sun,  J.  Wu,  and  C.  Yang,  “Data  represention  for  deep  learning
with  priori  knowledge  of  symmetric  wireless  tasks,”arXiv  preprint
arXiv:2005.08510, 2020.
[22]  S.  Ravanbakhsh,  J.  Schneider,  and  B.  Poczos,  “Equivariance  through
parameter-sharing,” inProc. Int. Conf. Mach. Learning, pp. 2892–2901,
## Jul. 2017.
[23]  K.  Xu,  J.  Li,  M.  Zhang,  S.  Du,  K.  Kawarabayashi,  and  S.  Jegelka,
“What can neural networks reason about?,” inProc. Int. Conf. Learning
## Representations, Apr. 2020.
[24]  W.  Brendel  and  M.  Bethge,  “Approximating  CNNs  with  Bag-of-local-
Features models works surprisingly well on ImageNet,”Proc. Int. Conf.
## Learning Representation, May 2019.
[25]  Z. Li, Q. Chen, and V. Koltun, “Combinatorial optimization with graph
convolutional  networks  and  guided  tree  search,”  inProc.  Adv.  Neural
Inform. Process. Syst., pp. 539–548, Dec. 2018.
[26]  Z.  Zhuang,  J.  Wang,  Q.  Qi,  H.  Sun,  and  J.  Liao,  “Toward  greater
intelligence in route planning: A graph-aware deep learning approach,”
IEEE Syst. J., vol. 14, no. 2, pp. 1658–1669, 2020.
[27]  K.  Hornik,  M.  Stinchcombe,  and  H.  White,  “Multilayer  feedforward
networks  are  universal  approximators,”Neural  networks,  vol.  2,  no.  5,
pp. 359–366, 1989.
[28]  K.   Pratik,   B.   D.   Rao,   and   M.   Welling,   “RE-MIMO:   Recurrent
and  permutation  equivariant  neural  MIMO  detection,”arXiv  preprint
arXiv:2007.00140, 2020.
[29]  Z.  Wu,  S.  Pan,  F.  Chen,  G.  Long,  C.  Zhang,  and  P.  S.  Yu,  “A
comprehensive  survey  on  graph  neural  networks,”IEEE  Trans.  Neural
Networks Learning Syst., pp. 1–21, 2020.
## [30]  M. Zaheer, S. Kottur, S. Ravanbakhsh, B. Poczos, R. R. Salakhutdinov,
and  A.  J.  Smola,  “Deep  sets,”  inProc.  Adv.  Neural  Inform.  Process.
Syst., pp. 3391–3401, Dec. 2017.
[31]  K.  Xu,  W.  Hu,  J.  Leskovec,  and  S.  Jegelka,  “How  powerful  are  graph
neural networks?,”Proc. Int. Conf. Learning Representation, May 2019.
[32]  Y.  Wang,  Y.  Sun,  Z.  Liu,  S.  E.  Sarma,  M.  M.  Bronstein,  and  J.  M.
Solomon,  “Dynamic  graph  CNN  for  learning  on  point  clouds,”ACM
Trans. Graphics, vol. 38, no. 5, pp. 1–12, 2019.
[33]  M.  Fey  and  J.  E.  Lenssen,  “Fast  graph  representation  learning  with
pytorch geometric,” inProc. Int. Conf. Learning Representations Work-
shops, May 2019.
[34]  T. N. Kipf and M. Welling, “Semi-supervised classification with graph
convolutional networks,”Proc. Int. Conf. Learning Representation, Apr.
## 2017.
[35]  H.  Dai,  B.  Dai,  and  L.  Song,  “Discriminative  embeddings  of  latent
variable models for structured data,” inProc. Int. Conf. Mach. Learning,
pp. 2702–2711, Jun. 2016.
[36]  C. R. Qi, H. Su, K. Mo, and L. J. Guibas, “Pointnet: Deep learning on
point sets for 3D classification and segmentation,” inProc. IEEE Conf.
Comput. Vision Pattern Recognition, pp. 652–660, Honolulu, HI, USA,
## Jul. 2017.
[37]  K. Shen and W. Yu, “FPLinQ: A cooperative spectrum sharing strategy
for device-to-device communications,” inProc. IEEE Int. Symp. Inform.
Theory, pp. 2323–2327, Jun. 2017.
[38]  A. Agrawal, B. Amos, S. Barratt, S. Boyd, S. Diamond, and J. Z. Kolter,
“Differentiable convex optimization layers,” inProc. Adv. Neural Inform.
Process. Syst., pp. 9562–9574, Dec. 2019.
[39]  R. Sato, M. Yamada, and H. Kashima, “Approximation ratios of graph
neural  networks  for  combinatorial  problems,”  inProc.  Adv.  Neural
Inform. Process. Syst., pp. 4083–4092, Dec. 2019.
[40]  P.  Barceló,  E.  V.  Kostylev,  M.  Monet,  J.  Pérez,  J.  Reutter,  and  J.  P.
Silva,  “The  logical  expressiveness  of  graph  neural  networks,”  inProc.
## Int. Conf. Learning Representations, Apr. 2020.
[41]  L.  Hella,  M.  Järvisalo,  A.  Kuusisto,  J.  Laurinharju,  T.  Lempiäinen,
K.  Luosto,  J.  Suomela,  and  J.  Virtema,  “Weak  models  of  distributed
computing,  with  connections  to  modal  logic,”Distributed  Comput.,
vol. 28, no. 1, pp. 31–53, 2015.
[42]  M.  Kubisch,  H.  Karl,  A.  Wolisz,  L.  C.  Zhong,  and  J.  Rabaey,  “Dis-
tributed  algorithms  for  transmission  power  control  in  wireless  sensor
networks,” inProc. IEEE Wireless Commun. Networking, pp. 558–563,
New Orleans, LA, USA, Mar. 2003.
[43]  D. P. Kingma and J. Ba, “Adam: A method for stochastic optimization,”
inProc. Int. Conf. Learning Representations, May 2014.

## 1
## When Deep Reinforcement Learning Meets
Federated Learning: Intelligent Multi-Timescale
Resource Management for Multi-access Edge
Computing in 5G Ultra Dense Network
Shuai Yu, Xu Chen, Zhi Zhou, Xiaowen Gong, and Di Wu
Abstract—Recently, smart cities, healthcare system and smart vehicles have raised challenges on the capability and connectivity of
state of the art Internet of Things (IoT) devices, especially for the devices in hot spots area. Multi-access edge computing (MEC) can
enhance the ability of emerging resource-intensive IoT applications and has attracted much attention. However, due to the time-varying
network environments, as well as the heterogeneous resources of network devices, it is hard to achieve stable, reliable and real-time
interactions between edge devices and their serving edge servers, especially in the 5G ultra dense network (UDN) scenarios.
Ultra-dense edge computing (UDEC) has the potential to fill this gap, especially in the 5G era, but it still faces challenges in its current
solutions, such as the lack of: i) efficient utilization of multiple 5G resources (e.g., computation, communication, storage and service
resources); ii) low overhead offloading decision making and resource allocation strategies; and iii) privacy and security protection
schemes. Thus, we first propose an intelligent ultra-dense edge computing (I-UDEC) framework, which integrates blockchain and
Artificial Intelligence (AI) into 5G ultra-dense edge computing networks. Then, in order to achieve real-time and low overhead
computation offloading decisions and resource allocation strategies, we design a novel two-timescale deep reinforcement learning
(2Ts-DRL) approach, consisting of a fast-timescale and a slow-timescale learning process, respectively. The primary objective is to
minimize the total offloading delay and network resource usage by jointly optimizing computation offloading, resource allocation and
service caching placement. We also leverage federated learning (FL) to train the2Ts-DRLmodel in a distributed manner, aiming to
protect the edge devices’ data privacy. Simulation results corroborate the effectiveness of both the2Ts-DRLand FL in the I-UDEC
framework and prove that our proposed algorithm can reduce task execution time up to31.87%.
Index Terms—Multi-access Edge Computing, Computation Offloading, Service Caching, Ultra Dense Network, Blockchain, Deep
## Reinforcement Learning, Federated Learning.
## F
## 1    INTRODUCTION
## N
Owadays, the advances in cloud computing and com-
munication technology are spawning a variety of intel-
ligent mobile and IoT devices, such as smart phones, Google
Glass  and  smart  meters.  Accompanied  by  the  intelligent
devices,  multiple  resource-intensive  mobile  and  IoT  appli-
cations  are  designed  to  enhance  the  user  experience,  such
as  wearable  cognitive  assistance,  augmented  reality,  and
collaborative 3D gaming. Such applications use complex al-
gorithms for camera tracking and object recognition, require
extensive computation power, high speed connection, real-
time  feedback  and  a  variety  of  cloud  computing  services.
Furthermore,  the  number  of  such  mobile  and  IoT  devices
is  anticipated  to  have  an  explosive  growth  in  the  5G  era,
which  will  result  in  the  congestion  of  the  cloud  comput-
ing  network.  In  light  of  this,  multi-access  edge  computing
(MEC)  [1],  [2]  and  ultra  dense  network  (UDN)  [3]  are
expected as effective solutions to meet the computation and
communication requirements, respectively. MEC provides a
capillary distribution of cloud computing capabilities to the
Shuai Yu, Xu Chen, Zhi Zhou and Di Wu are with the School of Data
and Computer Science, Sun Yat-sen University, Guangzhou, China, (E-mail:
{yushuai, chenxu35, zhouzhi9 and wudi27}@mail.sysu.edu.cn).
Xiaowen Gong is with the Department of Electrical and Computer Engineer-
ing at Auburn University, Auburn, AL, USA, (E-mail: xgong@auburn.edu).
## Corresponding Author: Xu Chen.
edge of network, enabling rich services and applications in
close  proximity  to  edge  devices.  UDN  can  offer  adequate
base band resources by deploying more base stations close
to the edge users.
Recently,  a  new  research  paradigm  named  ultra-dense
edge  computing  (UDEC)  [4]  emerges.  It  integrates  MEC
with UDN by deploying MEC servers on the base stations
of  UDN  [5],  [6].  This  integration  not  only  achieves  lower
data transmission delay, but also meets the requirement of
real-time computing. However, how to effectively integrate
MEC  with  UDN  becomes  a  critical  problem  in  the  future
development  of  5G,  and  is  under-explored  to  the  best  of
our  knowledge.  Note  that,  an  effective  integration  should
consider the following key issues:i) Full use of system re-
sources:by leveraging computation offloading [4], a mobile
application can be split into local parts (usually communi-
cation intensive) and offloaded parts (usually computation
intensive). Then, an edge server allocates a variety of system
resources  (e.g.,  computation,  communication,  storage  and
service)  to  process  the  offloaded  parts  [7].  The  problem
becomes  extremely  complex  in  the  UDEC  environments,
since  UDEC  has  massive  edge  devices  and  edge  servers
with heterogeneous computation resources (e.g., CPU, GPU)
and  communication  links  (e.g.,  cellular  and  D2D).  Thus,
it  is  necessary  to  fully  and  efficiently  utilize  the  system
arXiv:2009.10601v1  [cs.NI]  22 Sep 2020

## 2
resources to improve the UDEC performance.ii)  Dynamic
and  low-cost  scheduling:the  system  resources  in  UDEC
are usually diverse (e.g., various service caching placement
strategies, different CPU frequencies of mobile devices and
cloud/edge  servers,  memory)  and  time-varying  (e.g.,  net-
work  disconnection,  channel  state  and  backhaul  latency).
The distributed and heterogeneous natures of the resources
make the scheduling process more complex. Moreover, com-
putation offloading requires real-time application partition-
ing  and  low  overhead  resource  allocation.  Thus,  dynamic
and  real-time  scheduling  schemes  are  required  to  enhance
the quality of service (QoS) of edge devices.
iii) Privacy&security-preserving services:are crucial to
the  MEC-enabled  UDN,  since  the  interplay  of  heteroge-
neous edge devices and the migration of services across de-
vices cause a lot of security and privacy issues. Specifically,
for  many  cloud  services,  their  related  databases/libraries
usually  contain  edge  users’  sensitive  information  (e.g.,  lo-
cation,  account  information  and  medical  records  in  real-
life situations). Edge users may not trust the remote cloud
server, thus unwilling to offload the computation with their
private data to the server. Therefore, edge users are prone
to  offload  their  private  data  to  their  trusted  nearby  edge
servers with privacy-preserving techniques, such as Points-
of-Interest Services and Traffic Information Services [8].
In  this  context,  an  integrated  framework  is  required
to  jointly  optimizes  the  application  partitioning,  resource
allocation  and  service  caching  placement  for  UDEC  with
privacy  protection.  However,  the  delay  sensitivity  varies
for  the  above  issues,  and  the  complexity  of  the  optimiza-
tion  problem  is  very  high  for  the  joint  optimization  prob-
lem.  Recently,  deep  learning  [9]  and  blockchain  [10]  have
attracted  much  attention  of  researchers  in  edge  comput-
ing  fields.  Deep  learning  is  widely  exploited  in  wireless
communication  networks  (e.g.,  4G  and  VANET)  to  obtain
timely decision making (e.g., automatic resource allocation
and robotics). Blockchain provides reliable connections and
management of the computation, communication and stor-
age resources within the massive distributed edge nodes of
UDEC [10]. Thus, there is a pressing need to explore a novel
deep  learning  and  blockchain  based  scheduling  approach
for UDEC. In addition, federated learning (FL) [11], [12], [13]
is regarded as a useful tool for training deep learning agents
in a distributed manner, as FL can protect the personal data
privacy in the model training process.
In this article, we propose an intelligent ultra-dense edge
computing  (I-UDEC)  framework  that  jointly  optimizes  the
issues  of  application  partitioning,  resource  allocation  and
service  caching  placement  in  ultra-dense  edge  computing
environments.
The major contributions of this article are summarised as
follows:
•First, we propose an intelligent ultra-dense edge com-
puting (I-UDEC) framework and formulate the hetero-
geneous  resources  (including  computation,  communi-
cation and service) of the I-UDEC. We also introduce a
hybrid computation offloading strategy for the I-UDEC,
in which an edge user can offload its resource-intensive
tasks to: i) a remote cloud server (i.e., cloud computing),
ii) a nearby edge server (i.e., edge computing), or, iii) a
nearby  mobile  device  through  device-to-device  (D2D)
computation offloading.
•Then, since application partitioning, resource allocation
and  service  caching  placement  have  different  delay
sensitivities, we present a two-timescale deep reinforce-
ment  learning  (2Ts-DRL)  approach  to  jointly  optimize
the  above  issues  for  the  I-UDEC.  Specifically,  the2Ts-
DRLconsists  of  two  tiers  and  thus  operates  in  two
different  timescales.  The  bottom  tier  of  the2Ts-DRL
outputs delay sensitive decisions (i.e., application par-
titioning  and  resource  allocation  strategy)  in  a  fast
timescale, whereas the top tier outputs delay insensitive
decision  (i.e.,  service  caching  placement  strategy)  in  a
slow timescale.
•Last but not least, we use a FL-based distributed model
training method to train the DRL agent, in order to pro-
tect edge users’ sensitive service request information.
The rest of this article is organized as follows. Section 2
presents an overview of the related works. In Section 3, the
architecture, system model and computation offloading pro-
cess  are  presented  for  the  proposed  intelligent  ultra-dense
edge computing (I-UDEC) framework. Section 4 formulates
the  optimization  problems,  and  introduces  our  proposed
2Ts-DRLalgorithm. A federated learning-based distributed
model training method is presented in Section 5. Simulation
results  are  discussed  in  Section  6.  Finally,  conclusions  are
presented in Section 8.
## 2    RELATEDWORK
## 2.1    Ultra-dense Edge Computing
To  integrate  cloud  computing  functionalities  into  wireless
networks,  European  Telecommunications  Standards  Insti-
tute (ETSI) develops the concept of multi-access edge com-
puting  (MEC)  [1]  that  is  expected  to  play  a  key  role  in
meeting  the  requirements  of  5G.  Edge  servers,  which  are
located at the edge of MEC networks, can provide comput-
ing  resource,  storage  capability,  connectivity  and  various
services  for  edge  devices.  However,  due  to  the  limited
computation  resource  and  storage  capability  of  the  edge
servers,  only  a  few  edge  devices  can  be  served  by  each
single  server.  Thus,  dense  deployment  of  edge  servers  in
MEC  is  required,  especially  in  some  heavily  populated
urban areas (e.g., shopping malls and train stations). Ultra-
dense edge computing (UDEC) [4] is designed to tackle the
above  challenges,  by  deploying  MEC  servers  on  the  base
stations  in  ultra  dense  network  (UDN).  Due  to  the  dense
deployment of the edge servers, UDEC can provide a huge
computing functionalities and a variety of services close to
edge users, in order to meet the low latency demand of 5G.
For example, authors in [6] study the mobility management
issue  of  UDEC.  They  propose  a  new  user-centric  energy-
aware  mobility  management  (EMM)  scheme  to  optimize
communication  and  computation  delay.  At  the  same  time,
they also consider the long-term energy consumption con-
straints.
Recently, a lot of works pay much attention to the com-
putation  offloading  issue  of  UDEC.  For  example,  in  order
to  reduce  energy  consumption,  authors  in  [4]  propose  a
greedy-based offloading scheme in a multi-user ultra-dense
MEC  server  scenario.  However,  only  one  mobile  device  is

## 3
## Table 1: Key Notation
SymbolDefinition
## ED
edge device, including the 5G mobile users
and IoT devices.
SCceNB
edge server, refers to the small cell cloud-
enhanced e-Node B.
M={1,2,...,M}The set of EDs.
N={1,2,...,N}The set of SCceNBs.
## C
s
The storage capacity for the SCceNBs.
f
s
## ,f
u
The  CPU  frequency  for  each  single  CPU
core of the SCceNBs and EDs, respectively.
## Q
## SC
## ,Q
## ED
The  service  caching  placement  index  for
the SCceNBs and EDs, respectively.
## O= (V,D)
Task model, whereVrepresents the set of
sub-tasks,Ddenotes  the  data  dependen-
cies between the sub-tasks.
ξ
v
The workload (CPU cycles/number of in-
structions to be executed) of subtaskv.
ρ
v
Required cpu cycles a CPU core will per-
form per byte for the input data processed
by the sub-taskv.
## G
n
## (t)
The  task  queue  phase  of  SCceNBnin
decision periodt.
## E
n
## (t)
Offloading action for the task queueG
n
## (t)
in decision periodt.
## S
n
## (t)
The  composite  system  state  of  SCceNBn
at each decision periodt.
## K
n
## (t)
Wireless  resource  (i.e.,  subcarrier)  alloca-
tion strategy in decision periodt.
considered  in  their  model.  Authors  in  [5]  study  the  com-
putation offloading issue in UDEC. They propose a game-
theoretical  offloading  scheme  that  can  jointly  optimized
task offloading, computation frequency scaling and transmit
power  allocation.  Thus,  the  energy  consumption  on  the
mobile  terminal  side  can  be  minimized.  However,  service
caching placement is ignored in this article.
2.2    Artificial Intelligence in Edge Computing
Recently,  edge  intelligence  (EI)  [14],  [15],  [16],  [17],  [18],
[19],  aiming  to  integrate  artificial  intelligence  (especially
deep learning) services into edge computing, has attracted
much attention. On the one hand, EI aims to push artificial
intelligence computations from remote cloud to the network
edge, thus to achieve various real-time and reliable intelli-
gent  services.  For  example,  authors  in  [20]  design  a  food
recognition system for dietary assessment by leveraging EI.
The system operates in the edge computing environments,
aims to obtain the best-in-class recognition accuracy, as well
as  real-time  recognition.  On  the  other  hand,  EI  also  has
the  potential  to  solve  various  network  optimization  prob-
lems (i.e., resource allocation and offloading decision). For
example,  authors  in  [21]  present  an  integrated  framework
that  jointly  optimize  resource  allocation,  content  caching,
and  computation  offloading  for  vehicular  network.  In  or-
der  to  solve  the  problem  of  high  complexity  of  the  joint
optimization  problem,  they  propose  a  deep  reinforcement
learning  (DRL)  based  approach  to  achieve  automatic  deci-
sion  making.  However,  the  corresponding  training  time  is
very  long,  the  delay  sensitivity  for  different  optimization
objectives  (e.g.,  wireless  resource  allocation  and  content
caching placement) is neglected.
2.3    Blockchain in Edge Computing
Thanks to the advantages of security, privacy and scalability
of  blockchain.  Integrating  blockchain  to  edge  computing
has  been  widely  studied  in  recent  years.  First,  blockchain
plays  a  key  role  in  the  secure  data  transmission  for  edge
computing  networks.  For  example,  the  authors  in  [22]  de-
sign  a  blockchain-based  distributed  cloud  architecture  to
provides  low-cost  and  secure  access  to  the  fog  comput-
ing networks. The proposed framework also uses software
defined  networking  (SDN)  based  controller  to  minimized
the  end-to-end  delay  between  edge  devices  and  system
resources. Then, the decentralized P2P data storage manner
of blockchain can increase the availability and scalability of
edge computing networks. Since edge computing networks
keep  the  data  close  to  edge  devices  in  separate  storage
locations.  For  example,  authors  in  [23]  propose  a  novel
blockchain system for edge computing networks. The sys-
tem stores metadata items onto blocks instead of actual data
of end users by compressing the storage of blocks. They also
provide a strategy that can achieve optimal places to store
data and blocks. Last but not least, blockchain also enables
computation  offloading  in  edge  computing  networks.  Au-
thors in [23] propose a blockchain-enabled computation of-
floading strategy in mobile edge computing environments.
The  main  objective  of  the  strategy  is  to  guarantee  data
integrity  in  the  computation  offloading  process.  They  also
use the nondominated sorting genetic algorithm III (NSGA-
III) to achieve a balanced resource allocation strategy.
In  this  article,  we  present  a  novel  two-timescale  deep
reinforcement learning (2Ts-DRL) algorithm. The algorithm
consists  of  a  fast-timescale  and  a  slow-timescale  learning
process,  in  order  to  achieve  real-time  and  low  overhead
computation  offloading  decisions  and  resource  allocation
strategies in a fast-timescale and optimized service caching
placement  scheme  in  a  slow-timescale.  We  also  leverage
federated  learning  (FL)  to  train  the2Ts-DRLmodel  in  a
distributed manner, aiming to protect the edge devices’ data
privacy and reduce the training overhead. By this way, the
total  offloading  delay  and  network  resource  usage  can  be
optimized.
## 3    PROPOSED   INTELLIGENT   ULTRA-DENSE   EDGE
## COMPUTING
In this section, we will present an artificial intelligence and
blockchain  enhanced  ultra-dense  edge  computing  frame-
work,  i.e.,  the  intelligent  ultra-dense  edge  computing  (I-
UDEC), as shown in Fig. 1. Specifically, we first present the
architecture  of  the  I-UDEC  framework.  Then,  the  network
model  and  service  caching  model  for  the  I-UDEC  will  be
presented. At last, we elaborate the computation offloading
process for I-UDEC. For ease of reference, the key notations
for system model are shown in TABLE. 1.
3.1    The Architecture of I-UDEC
The  I-UDEC  is  realized  by  enhancing  the  following  three
main  functions  of  UDEC,  i.e.,  i)  computation  offloading,
ii)  resource  allocation  and  iii)  service  caching  placement.
Computation offloading plays a critical role of UDEC, since
edge devices can offload their computation intensive tasks

## 4
## I-UDEC
framework
## Artificial
## Intelligence
## Blockchain
Computation	offloading
Service	placement
Resource	allocation
## UDEC
## Secure
transmission
Borrowging	and
lending
## Privacy
protection
## Real-time
## Low-overhead
## Secure
migration
Figure  1:  Artificial  intelligence  and  blockchain  enhanced
ultra-dense edge computing framework.
to  their  nearby  resourceful  edge  servers.  Thus,  real-time
offloading decision making can speed up the task execution
time as well as saving the battery lifetime of edge devices. To
this end, the computation offloading process is enhanced by
an artificial intelligence approach (i.e., deep Q-learning, as
will be explained in Section 4) to achieve real-time decision
making. On the other hand, during computation offloading,
some  security  issues  (e.g.,  jamming  attacks  and  sniffer  at-
tacks) could be launched to disable the UDEC. Thus, secure
blockchain communication (including encryption, address-
ing and so on) is applied to ensure the efficient and reliable
cooperation  of  UDEC  networks.  In  UDEC,  computation,
communication and storage resources are distributed at the
network edge, thus are hard to be managed. To this end, an
AI-based automatic resource allocation scheme is designed
(as will be explained in Section 4) for the I-UDEC. Besides,
a  blockchain  based  dynamic  coordination  mechanism  (in-
volves resource borrowing and lending) should be consid-
ered for the edge servers. At last, a federated learning based
model  training  method  is  presented  to  protect  the  edge
devices’ data privacy. Blockchain-based service migration is
considered  to  guarantee  the  security  during  the  migration
of services across multiple edge servers.
Specifically,  the  proposed  I-UDEC  framework  is  illus-
trated in Fig. 2. It consists of: i) user plane, ii) data plane and
iii)  control  plane.  The  user  plane  is  composed  of  the  edge
devices  (EDs,  such  as  5G  smart  phones  and  IoT  sensors)
who have computation offloading requirements, as shown
in  Fig.  2.  The  data  plane  corresponds  to  i)  remote  cloud
server,  and  ii)  edge  servers  deployed  close  to  EDs.  In  ad-
dition, blockchain-based data plane cache is also applied to
i)  solve  the  problem  of  saturation  attacks  by  caching  the
missing  packets,  or  ii)  deal  with  the  flooding  attacks  by
caching  the  flood  packages.  The  control  plane  is  realized
by  UDN  controller  deployed  at  macro  base  station  (MBS).
The  control  functionalities  (i.e.,  monitoring,  computation
offloading actions, resource allocation strategies and service
caching placement) are centralized at the controller (i.e., the
macro  base  station  in  Fig.  2).  Note  that  blockchain-based
network monitoring [10] is applied in this plane to prevent
malicious  behaviors  (e.g.,  DDoS  attack,  packet  saturating).
From  a  global  view  of  the  system  states,  the  controller  is
responsible for collecting and maintaining the lists of EDs’
information,  edge  server  information,  service  information
and application information, so as to optimize the network
configurations on demand. The ED information list includes
data such as the computation and communication capacities
for each ED. edge server information list maintains the data
of  computation,  storage  and  communication  capacities,  as
well  as  the  fronthaul  delay  for  each  edge  server.  Service
information  list  consists  of  current  service  caching  place-
ment  strategy  for  the  edge  servers  and  EDs.  Application
information includes computation offloading requirements,
which  consists  of  the  application  type,  required  service
type,  data  amount  and  required  CPU  cycles.  Typically,  an
ED  reports  the  edge  device  information  and  application
information  to  the  nearest  serving  edge  server,  when  it
has  computation  offloading  requirements.  Then,  the  edge
server integrates multiple EDs’ information and edge server
information  together  and  transmits  to  the  controller.  The
controller receives and trains the data through deep learning
and  federated  learning  modules  (as  will  be  explained  in
Section 5). At last, the controller makes i) joint computation
offloading  and  resource  allocation  decisions  for  the  edge
servers and EDs in a fast timescale and ii) service caching
placement strategies for the edge servers in a slow timescale.
## 3.2    Network Model
In  this  article,  we  consider  the  small  cell-based  MEC  [24],
[25].  The  edge  servers  of  the  small  cell-based  MEC  are
called  small  cell  cloud-enhanced  e-Node  B  (SCceNB).  The
EDs  communicates  to  the  SCceNBs  through  wireless  link,
while  the  SCceNBs  are  connected  to  the  MBS  and  remote
cloud server via high speed fronthaul links. Compared with
the  edge  devices,  SCceNBs  are  equipped  with  more  com-
putation  and  storage  resources.  We  consider  our  I-UDEC
framework operates in an ultra-dense edge computing net-
work  that  formed  by  a  remote  cloud  server,  a  macro  base
station,  a  setN={1,2,...,N}of  SCceNBs  and  a  set
M={1,2,...,M}of  EDs  within  the  coverage  of  SCceNB
n(n∈ N),  as  shown  in  Fig.  2.  Assume  that  the  EDm
(m∈ M)is  equipped  withX
m
cpu  cores,  each  SCceNB
is  equipped  withYcpu  cores.  Thus,  each  SCceNB  can
server at mostYEDs at the same time. LetC
s
denotes the
storage  capacities  for  SCceNBn.f
s
andf
u
represent  the
CPU  frequency  for  each  single  CPU  core  of  the  SCceNBs
and EDs, respectively.
In our I-UDEC framework, each ED can offload its tasks
through  establishing  a  cellular  link  with  a  SCceNB,  or  a
D2D  link  with  another  ED.  Assume  that  the  cellular  and
D2D  links  are  based  on  the  orthogonal  frequency  division
multiple-access (OFDMA) [26]. It means that theMEDs in
the  coverage  of  SCceNBnare  separated  in  the  frequency
domain,  and  thus  do  not  interfere  with  each  other.  For
the  sake  of  simplicity,  we  utilize  a  subcarrier-based  fixed
channel assignment (FCA) scheme [27] within theMEDs.
There areKavailable subcarriers for a SCceNB to serve EDs.
The bandwidth of each subcarrier isB.
## 3.2.1  Cellular Link Model
During  one  scheduling  period,  assume  that  the  locations
of  EDs  are  fixed  and  the  wireless  channels  between  EDs
and  SCceNSs  are  stable.  Note  that  they  may  change  in
different scheduling periods due to EDs’ mobility. Based on

## 5
## Macro	Base	Station
SCceNB	1
## Edge	Device	1
Blockchain	based
distributed	cloud
## Core	Network
SCceNB	2
## Edge	Device	2
## Core	1
## Core	2
## CPU
## Core	1
## Core	3
## CPU
## Core	2
## Core	4
## 1
Mobile	APP	1
## 23
## 4
## Mobile	App	2
## 12
## 3
## 4
## Storage
## Unit
## Wireless
## Unit
## Storage
## Unit
## Wireless
## Unit
## Core	1
## Core	3
## CPU
## Core	2
## Core	4
## Wireless
## Unit
## Storage
## Unit
## Edge	Cloud
## Services
## Edge	Device	3
## Edge	Device	4
## Fronthaul
SCceNB	3
User	PlaneData	Plane
## Control	Plane
1.Edge	Device	Information
2.SCceNB	Information
3.Mobile	App	Information
4.Service	Information
## Computation	Offloading
Decisions	and	Resource
Allocation	strategies
## Deep	Learning
## Module
## Cache	Placement
## Strategy
## Fedrated
## Averaging
## Incoming
## Apps
## Task	Queue
Blockchain based
cache
Blockchain based
network monitoring
Figure 2: Illustration of intelligent ultra-dense edge computing (I-UDEC) framework for ultra-dense networks.
the above assumptions, the maximum uplink data rate (in
bps) between EDm(m∈M)and SCceNBn(n∈N), over
an additive white Gaussian noise (AWGN) channel, can be
expressed as follows:
r
ul
m,n
## =K
n
m
·B·log
## 2
## (
## 1 +
p
u
m
## |h
ul
m,n
## |
## 2
## Γ(g
ul
## )d
β
m,n
## N
## 0
## )
## ,(1)
wherep
u
m
refers to the transmit power for the EDm,d
m,n
denotes the distance between EDmand SCceNBn, andN
## 0
denotes  the  noise  power.K
n
m
represents  that  the  SCceNB
nallocatesK
n
m
subcarriers to EDm(i.e., a communication
resource allocation scheme). In the Rayleigh-fading environ-
ment,h
ul
m,n
denotes the channel fading coefficient between
EDmand  SCceNBn,g
ul
refers  to  the  target  uplink  BER
andβis  the  path  loss  exponent.Γ(BER)  =−
2log(5BER)
## 3
is the SNR margin introduced to meet the desired target bit
error  rate  (BER)  with  a  QAM  constellation.  In  this  work,
we  assume  that  these  parameters  are  uncontrollable,  sim-
ilar  to  the  assumptions  that  are  made  in  [28].  Then,  the
uplink  rate  index  is  fed  to  an  uplink  rate  weight  matrix
## R
## UL
n
## = [r
ul
m,n
## ]
## 1×M
. Note that in the ultra-dense edge com-
puting  network,  the  EDs  reserve  a  part  of  resource  blocks
for  transmitting  pilot  signals.  The  SCceNB  can  estimate
the uplink channels by comparing the received signals and
the  pilot  signals.  Finally,  the  SCceNBs  send  the  estimated
channels to the controller through via high speed fronthaul
links.  In  practice,  the  channel  gain  can  be  well  estimated
(with small random noise). If the channel state is not perfect
estimated,  our  proposed  deep  reinforcement  learning  can
actually  achieve  a  very  good  approximation  of  the  true
state due to the powerful learning capability of deep learn-
ing  over  rich  experienced  learning  samples,  which  can  be
verified  by  numerical  successful  application  examples  of
deep  reinforcement  learning  including  intelligent  wireless
communications [29], [30].
3.2.2  D2D Link Model
In  the  proposed  I-UDEC  framework,  each  ED  can  offload
his computation to another ED in proximity through a D2D
link.  For  example,  two  edge  devices  ED  4  and  ED  2  (as
shown  in  Fig.  2)  can  offload  computation  to  each  other  if
their  distance  is  less  than  a  pre-defined  thresholdR
d
,  as
in [31]. Letr
d2d
i,j
denote the D2D data rate from EDitojas
follows:
r
d2d
i,j
## =K
n
m
·Blog
## 2
## (
## 1 +
p
d2d
i
## |h
d2d
i,j
## |
## 2
## Γ(g
d2d
## )d
β
i,j
## N
## 0
## )
,(i,j∈M),(2)
whereh
d2d
i,j
is  the  channel  fading  coefficient  for  D2D  link,
p
d2d
i
refers  to  the  D2D  transmission  power  of  EDi,d
i,j
represents the distance between EDiandjandg
d2d
denotes
the target BER for D2D link. Then, the D2D rate index is fed
to an D2D rate weight matrixR
## D2D
n
## = [r
d2d
i,j
## ]
## M×M
## .
In this article, we focus on the uplink energy consump-
tion  of  EDs,  and  ignore  the  downlink  and  computation
energy consumption on the SCceNBs side. On the one hand,
for most computation-intensive applications, the data size of
outputs sent back in the downlink is much smaller than the
data size of inputs in the uplink (the ratio could be as low
as  1/30  [32]).  On  the  other  hand,  the  energy  consumption
of  uplink  transmission  is  about  5.5  times  as  much  as  that
consumed  in  the  downlink  reception.  Thus,  the  energy
consumption of downlink reception is much less than that
of uplink transmission. In addition, the SCceNBs are usually
deployed in fixed areas with sufficient energy supply.
## 3.2.3  Service Caching Model
As  stated  earlier,  SCceNBs  and  EDs  have  storage  space
to  store  data  associated  with  specific  computing  services.
Service  is  an  abstraction  of  mobile  applications  that  is
managed by servers (i.e., remote cloud, SCceNBs and EDs
in  this  work)  and  requested  by  EDs.  Running  a  particular
service  (e.g.,  mobile  gaming,  virtual  reality  and  Google
translator)  requires  caching  the  related  data  (e.g.,  libraries

## 6
## Input
## Layer
## Hidden
## Layer
## Output
## Layer
## ...
## ...
## ...
## ...
Deep	Neural	Network	(DNN)
v
## 1
## ...
## Raw
## Data
## Input
ξ
## 2
ξ
## 1
v
## 2
ξ
n-1
ξ
n
v
## V-1
v
## V
d
## V-1,V
## Output
d
## 1,2
## Task
## Result
Computational	task
weightsweights
Figure  3:  An  illustrative  task  model  of  DNN  model  parti-
tion [33].
and  databases)  on  the  servers.  LetQ={1,2,...,Q}rep-
resents  a  library  which  consists  ofQservices.  Note  that
the  services  are  cached  at  one  or  multiple  servers  (i.e.,
remote  cloud,  SCceNBs  and  EDs).  Each  serviceq(q∈ Q)
requires a storage spacec
q
. Note that the SCceNBs and EDs
have limited storage capacities storing part of the popular
services,  whereas  the  remote  cloud  server  has  a  infinite-
capacity  storage  storing  all  theQservices.  Let  weight
matricesQ
## SC
## =  [k
s
q
## ]
## 1×Q
(q=  1,2,...,Q)represent  the
service caching placement index for the SCceNBs (i.e., all the
SCceNBs share the same service caching placement scheme
## Q
## SC
). Each elementk
s
q
∈{0,1}denotes the service caching
placement index for the serviceq,k
s
q
= 1means the serviceq
is cached in the SCceNBs,k
s
q
= 0means the servicekis not
cached.  Similarly,  let  weight  matricesQ
## ED
## =  [k
u
m,q
## ]
## M×Q
(m= 1,...,M;q= 1,2,...,Q)represent the service caching
placement  index  for  the  EDs.  Each  elementk
u
m,q
## ∈ {0,1}
denotes  the  service  caching  placement  index  for  the  ED
m,k
u
m,q
=  1means  the  serviceqis  cached  in  the  EDm,
k
u
m,q
=  0means  the  servicekis  not  cached.  In  this  work,
we consider a more practical service caching placement sce-
nario. Thus, the matrixQ
## SC
is centralized and dynamically
maintained  by  the  I-UDEC  controller  (i.e.,  the  macro  base
station),  and  the  matrixQ
## ED
is  distributed  and  statically
managed by the EDs.
## 3.2.4  Task Model
In this article, we consider a fine-grained task partitioning
manner [34], and split a computational taskOinto multiple
sub-tasks. LetO= (V,D), whereVrefers to the set of sub-
tasks,Ddenotes  the  data  dependencies  between  the  sub-
tasks. Assume thatVrepresents the number of sub-tasks in
taskO(i.e.,V=|V|).  Each  sub-taskv(v∈ V)can  be:  i)
offloaded to a cloud server, i) offloaded to an edge server,
or  iii)  executed  locally  in  the  edge  device.  Note  that  the
outputs of some sub-tasks are the inputs of others, thus, the
dependencies has great influence on the task execution and
computation offloading, and can not be ignored. Generally,
there exists three typical dependency models: i) sequential,
ii)  parallel  and  iii)  general  dependency  [35].  Take  the  task
of  deep  neural  network  (DNN)  model  partition  [33]  with
sequential  dependency  as  an  example.  In  order  to  reduce
the  burden  of  edge  intelligence  applications  execution  on
end devices, DNN model partition can split a DNN training
phase  (i.e.,  the  computational  taskO)  into  multiple  sub-
tasks  (i.e.,  the  hidden  layers  of  DNN),  as  shown  in  Fig.  3.
By dynamically offloading the resource intensive sub-tasks
to the edge server, DNN model partition can speed up the
inference process. In this work, we consider the sequential
dependency task model in our framework.
Let a parameter tuplek
v
## =〈v,ξ
v
## ,d
u,v
## ,d
v,w
## ,q(v)〉char-
acterize the subtaskvof taskO, wherevis the current sub-
task,uandwrefer to the previous sub-task and next sub-
task  ofv,ξ
v
(v∈ V)  denotes  the  workload  of  sub-taskv,
q(v)represent  the  required  service  of  sub-taskv.d
u,v
and
d
v,w
refer  to  the  input  and  output  data  size  of  sub-taskv
(e.g.,  weights  of  the  DNN  model),  respectively.  Letρ
v
## (in
CPU cycles/byte) denote the required cpu cycles a CPU core
will  perform  per  byte  for  the  input  data  processed  by  the
sub-taskv(i.e.,  complexity  of  sub-taskv).  Thus,  we  have
ξ
v
## =ρ
v
## ·d
u,v
## .
3.3    Computation Offloading in I-UDEC
In  this  article,  the  process  of  computation  offloading  in
the  I-UDEC  framework  consists  of  the  following  phases:
i)  service  caching  placement,  ii)  computation  offloading
decisions  and  iii)  resource  allocation.  Firstly,  due  to  the
limited storage capabilities of SCcsNBs, an optimal service
caching placement strategy for the the SCcsNBs is required
to  shorten  the  service  distance  between  EDs  and  their
serving SCcsNBs. However, unlike the remote cloud which
equipped with huge computation and storage resource, an
individual SCceNB with limited resource allows only part of
the services to be cached at a time. Thus, the key problems
for  service  caching  in  I-UDEC  are  i)  how  to  estimate  the
popularity  of  services  and  cache  the  popular  services,  ii)
how to balance the tradeoff between multiple services and
finite storage capacity of SCceNBs. Secondly, a fine-grained
application partitioning strategy is used to reduce task ex-
ecution time and improve quality-of-service (QoE) for EDs.
Fine-grained  application  partitioning  divides  a  mobile  ap-
plication into multiple sub-tasks, and dynamically offloads
only the computation-intensive subtasks of the application.
Note that real-time and dynamic partitioning allows mobile
devices  to  obtain  the  highest  benefit  through  computation
offloading, thus plays a critical role in UDEC networks. At
last,  SCceNBs  need  to  allocate  computation,  communica-
tion and storage resources to the offloaded subtasks. After
partitioning  mobile  applications,  SCceNB  need  to  allocate
available  system  resources  to  process  the  offloaded  parts.
Thus, an efficient resource allocation scheme will minimize
the  system  resource  usage,  and  significantly  improve  the
experience  of  edge  devices.  To  this  end,  it  makes  sense  to
jointly optimize the service caching placement, application
partitioning and resource allocation for the I-UDEC.
To this end, the computation offloading process for the
I-UDEC framework is illustrated in Fig. 4. In this work, we
consider  a  hybrid  computation  offloading  scenario  for  the
I-UDEC,  which  means  that  an  ED  can  either  execute  sub-
tasks locally, or offload computation-intensive sub-tasks to i)
another ED through D2D link, ii) a SCceNB through wireless

## 7
## Core	1
## Core	5
## Core	2
## Core	6
## Core	3
## Core	7
## Core	4
## Core	8
## ED	1ED	2
## Core	1
## Core	2
## CPU
## Core	1
## Core	3
## CPU
## Core	2
## Core	4
v
## 1
Mobile	APP	1
v
## 2
v
## 3
v
## 4
## Mobile	App	2
v
## 1
v
## 2
v
## 3
## Storage
## Unit
## Wireless
## Unit
## Storage
## Unit
## Wireless
## Unit
## ED	3
## Core	1
## Core	3
## CPU
## Core	2
## Core	4
## Mobile	App	3
v
## 1
v
## 2
## Storage
## Unit
## Wireless
## Unit
SCceNB	1
## CPU
## Wireless
## Unit
## Storage
## Unit
## Edge	Cloud
## Services
## ED
## 1
v
## 2
## ...
## ED
## 1
v
## 3
## ED
## 2
v
## 2
## ED
## 3
v
## 1
## Deep	Learning
## Module
## ED
## 1
v
## 2
## ...
## ED
## 1
v
## 3
## ED
## 2
v
## 2
## ED
## 3
v
## 1
Task	information
uploading
Computation	offloading
decisions:
-1:	offload	to	remote
server
0:	offload	to	SCceNB
m	(m=1,2,...,M)	:
offload	to	ED	m
## -1
## 0
## 1
## 3
Local	Task	QueueLocal	Task	Queue
v
## 2
v
## 3
v
## 2
## Local	Task	Queue
v
## 1
## Virtual	Task
## Queue
## Offloadng	Decision
## Queue
Figure 4: Computation offloading process for I-UDEC.
uplink, or iii) remote cloud server through wireless uplink
and high speed fronthaul. Furthermore, we assume that the
offloading decision making operates in a time-slot structure,
and the decision making period is discrete time framest∈
## T={0,1,2,...,T}.
In  the  I-UDEC  framework,  we  consider  each  ED  is
served  by  its  closest  SCceNB.  Each  SCceNB  manages  a
virtual task queue to store the information of the sub-tasks
pending  for  execution  and  outputs  a  queue  of  offloading
decisions  for  edge  devices,  as  shown  in  Fig.  4.  Let  matrix
## G
n
## (t)  ={g
## 1
## (t),g
## 2
## (t),...,g
l
(t)}represents  the  task  queue
phase of SCceNBnin decision periodt, whereldenotes the
maximum queue length for the task queue.g
i
## (t) ={m,k
v
## }
denotes  a  parameter  vector  for  theith  element  in  the  task
queue.
DefineE
n
## (t)  ={e
## 1
## (t),e
## 2
## (t),...,e
l
(t)}as  the  computa-
tion offloading action for the task queueG
n
(t)in decision
periodt, wheree
i
## (t) (e
i
## (t)∈ {−1,0,1,2,...,l})represents
the offloading action forg
i
(t), as shown in Fig. 4.e
i
## (t) =−1
denotes to offload the sub-taskving
i
(t)to the remote cloud
server,e
i
(t)  =  0represents  to  offload  the  sub-task  to  the
serving SCceNB, ande
i
(t) =j(j= 1,2,...,M) indicates to
offload the sub-task to the EDj. Note thatm=jrepresents
the local execution.
Based on the above assumptions, we can obtain the total
execution time of the sub-tasks in the current task queue in
## G
n
(t)as follows:
## T
exe
## (t) =
l
## ∑
i=1
t
exe
i
## (t),(3)
wheret
exe
i
represents the execution time for theith element
g
i
## (t) ={m,k
v
}in the current task queueG
n
(t)as follows:
t
exe
i
## (t) =
## 
## 
## 
## 
## 
## 
## 
## 
## 
## 
## 
## 
## 
## 
## 
## 
## 
## 
## 
## 
## 
## 
## 
## 
## 
## 
## 
## 
## 
## 
## 
## 
## 
ρ
v
## ·d
u,v
## X
m
## ·f
u
## ,e
i
(t) =j,1≤j≤M,j=m;
ρ
v
## ·d
u,v
## X
j
## ·f
u
## +
d
u,v
r
d2d
m,j
,  e
i
(t) =j,1≤j≤M,j6=m,
k
u
j,q(v)
## = 1;
ρ
v
## ·d
u,v
f
s
## +
d
u,v
r
ul
m,n
, e
i
## (t) = 0,k
s
q(v)
## = 1;
d
u,v
r
ul
m,n
## +t
e
n
## ,e
i
## (t) =−1,else.
## (4)
Note thatk
u
j,q(v)
= 1guarantees the requires serviceq(v)of
subtaskvis  cached  in  EDj,  if  EDmdecides  to  offload
his  subtask  subtaskvto  EDjthrough  D2D  offloading.
## Similarly,k
s
q(v)
=  1guarantees  requires  serviceq(v)of
subtaskvis  cached  in  SCceNBn,  if  EDmperforms  edge
offloading  (i.e.,  offload  his  subtask  to  the  nearby  SCceNB
n).t
e
n
refers  to  the  end-to-end  latency  between  SCceNBn
and  the  remote  cloud  server,  when  EDmperforms  cloud
offloading.
## 4    PROBLEMFORMULATION  ANDALGORITHMDE-
## SIGN
In this section, we will formulate the optimization problem
of joint application partitioning, resource allocation and ser-
vice caching placement in the I-UDEC framework. The main
objective of the optimization problem is to jointly minimize
the  tasks’  long-term  execution  time  and  system  resources’
usage  (i.e.,  computation,  communication  and  storage  us-
age).  To  this  end,  we  utilize  deep  Q-learning  (DQL)  algo-
rithm  to  tackle  the  formulated  optimization  problem,  and
present a novel two-timescale deep reinforcement learning
(2Ts-DRL) approach to train the decision agent, as shown in
## Fig. 5.
In reinforcement learning (RL) [9], an agent can period-
ically  learn  to  take  actions,  observes  the  most  reward  and
automatically adjusts its strategy in order to obtain the opti-
mal  policy.  For  example,  Q-learning  [14]  is  a  widely  used
model-free  RL  algorithm  in  the  literature.  In  Q-learning,
decision  agent  can  reach  to  the  best  policy  by  estimating
the Q-function (be defined as the state-action function). Q-
function  utilizes  the  samples  which  are  obtained  during
the  interactions  with  the  environment  to  approximate  the
values of state-action pairs. However, it is time-consuming
for  RL  to  obtain  the  best  policy,  since  RL  must  explore
and  gain  knowledge  of  the  whole  environment.  Thus,  RL
is  unsuitable  and  inapplicable  to  large-scale  networks,  es-
pecially  for  the  ultra  dense  network  environment  in  the
I-UDEC.  Deep  learning  is  introduced  as  a  state-of-the-art
technique  to  tackle  the  above  limitation  of  RL,  and  opens
a novel research field, namely deep reinforcement learning
(DRL). DRL improves the learning speed and reinforcement
learning  performance by  leveraging  deep  neural networks
(DNNs) to train the learning model.
Deep   Q-Learning   (DQL)   algorithm   which   integrates
deep learning into reinforcement learning, is introduced to
solve the problem of small state space and action space in Q-
learning. The DQL implements a Deep Q-Network (DQN)

## 8
## Resource
## Allocation	Strategies
## Computation
Offloading	decisions
## Input	Layer
## DQN
## 1
## ............
## Hidden
## Layer
## Output
## Layer
## Service	Caching
## Placement
## Action
## DQN
## 2
## ............
## Hidden
## Layer
## Output
## Layer
## Actions
SCceNB	n
## Fronthaul
## Delay
ED	m
## Remote
## Cloud
## Current	System	State
and	Available	Resources
## Uplink
## Chanel	State
## Available
## Subcarriers
D2D	Chanel
## State
## Computation
## Resource
## Storage
## Resource
## Mobile	Applications
## ...
## ...
## Incoming
## Apps
## Task	Queue
## Tier	1
## Tier	2
## Computation
## Resource
## Storage
## Resource
## Computation
## Resource
## Storage
## Resource
## Input	Layer
ED	m
## ED	M
## ED	1
Figure 5: Proposed two-timescale deep reinforcement learn-
ing (2Ts-DRL) framework.
instead of the Q-table of Q-learning, thus, the learning speed
is significantly improved.
Note that, in the I-UDEC framework, the application par-
titioning, resource and service caching placement strategies
have  different  delay  sensitivities.  To  this  end,  we  present
a  novel  two-timescale  deep  reinforcement  learning  (DRL)
method to jointly optimize the above issues in two different
timescale. Specifically, we design a two-tier structure deep-
Q network (DQN) agent for the DRL, which operates in two
different timescales, as shown in Fig. 5. The bottom tier of
the agent outputs delay sensitive decisions (i.e., application
partitioning  and  resource  allocation  strategies)  in  a  fast
timescale,  whereas  the  top  tier  outputs  delay  insensitive
decision (i.e., service caching placement strategy) in a slow
timescale.
Specifically, we model the problem as a Markov decision
process  (MDP)  [36],  and  formulate  the  state  space,  action
space and reward function of the MDP as follows.
## 4.1    State Space
At  the  beginning  of  each  decision  periodt,  the  EDs  send
the  information  of  their  computation  offloading  requests,
current  service  caching  placement  strategy  and  available
resource  to  their  nearby  SCceNBs  and  the  controller  (i.e.,
the macro base station in Fig. 2). Then, each SCceNB receives
the uploaded information, and builds a virtual task queue
## G
n
(t)(n∈ N). Thus, the system state of SCceNBnat each
decision  periodtis  composed  of  the  task  queue  state  and
the available resource state, which is given as follows:
## S
n
(t) ={K(t),R
## UL
n
## ,R
## D2D
n
## ,Q
## SC
(t),Q
## ED
(t),G
n
(t),X
n
## (t),
## Y
n
(t),Z
n
## (t)},
## (5)
whereK(t)denotes the available subcarriers to be allocated
at  decision  periodt.R
## UL
n
andR
## D2D
n
are  the  uplink  and
d2d  data  rate  weight  matrices,  respectively.Q
## SC
## (t)and
## Q
## ED
(t)denote the service caching placement state for the
SCceNBnandMEDs  at  decision  periodt,  respectively.
## G
n
(t)refers  to  the  current  task  queue  state.Y
n
## (t)   =
## {y
## 1
## (t),y
## 2
## (t),...,y
## Y
(t)}is the current computation resource
(i.e., CPUs) state, wherey
i
(t) = 1 (i= 1,2,...,Y)represents
theith CPU core of SCceNBnis available, andy
i
## (t) = 0,
not  available.  Similarly,X
n
## (t)  ={x
## 1
## (t),x
## 2
## (t),...,x
## M
## (t)}
is the current computation resource theMEDs within the
coverage  of  SCceNBn,  wherex
j
(t)  =  1 (j=  1,2,...,M)
represents the computation resource of thejth ED is avail-
able, andx
j
(t) = 0, not available.Z
n
## (t) ={q
v
,v∈G
n
## (t)}
represent the set of required services for the subtasks in the
task queue.
## 4.2    Action Space
In  the  I-UDEC  framework,  the  decision  agent  has  to  take
the  following  three  actions:  i)  application  partitioning  ac-
tionsE
n
(t)for  the  current  task  queueG
n
(t),  ii)  wire-
less  resource  (i.e.,  subcarrier)  allocation  strategyK
n
## (t)  =
## {K
n
## 1
(t),K
n
## 2
(t),...,K
n
## M
(t)}, whereK
n
m
(t) (m= 1,2,...,M)
represents the number of subcarriers that allocates to the ED
mat  decision  periodt,  and  iii)  service  caching  placement
policyQ
## SC
(t)for the SCceNBs. Note thatE
n
(t)andK
n
## (t)
are  delay  intensive  actions,  which  must  be  made  immedi-
ately (i.e., real-time resource scheduling). WhereasQ
## SC
## (t)
is a delay insensitive action, because SCceNBs do not have
to frequently update their cached services. Thus, we assume
a  time  intervalαtfor  SCceNBnto  update  their  cached
services.  It  means  that  the  SCceNBs  update  their  service
caching strategyQ
## SC
## (t)everyαtseconds.
## 4.3    Reward Function
In order to minimize the overall task execution time for the
EDs and reduce the system resource usage of I-UDEC, we
consider  a  comprehensive  revenue  of  the  I-UDEC  frame-
work as the system’s reward. The revenue combines of the
computation, communication and storage resources usage,
as well as the task execution time for the EDs.
For the delay insensitive service caching placement strat-
egy  (i.e.,  tier  1  in  Fig.  5),  given  the  system  stateS
n
## (t),
service  request  historyZ
n
(t−αt,t−1),  current  service
caching placement strategiesQ
## SC
(t),Q
## ED
(t)and resource
allocation  strategyK
n
(t)at  current  decision  periodt,  the

## 9
immediate rewardR
s
(t)of service caching can be expressed
as follows:
## R
c
## (t) =ζ
## 1
## T
exe
## (t)
## T
loc
## (t)
## +ζ
## 2
## ∑
## Q
q=1
k
s
q
## C
s
## ,
s.t.T
exe
(t)6T
loc
## (t),
## Q
## ∑
q=1
k
s
q
## 6C
s
## ,
## (6)
whereζ
## 1
andζ
## 2
denote  weight  factors.T
loc
(t)is  the  total
local execution time for the subtask in the current task queue
as follows:
## T
loc
## (t) =
l
## ∑
i=1
ρ
v
## ·d
u,v
## X
m
## ·f
u
## ,v∈g
i
## (t).(7)
Note that we use the service request historyZ
n
## (t−αt,t−1)
to estimate the popularity of the services, and the SCceNBs
prone  to  cache  the  most  popular  services  to  enhance  their
cache  hit  probability.  The  first  term  ofR
c
(t)in  (6)  is  a
normalized execution time index, and the first constraint of
(6) guarantees the total execution time through computation
offloading must less than the time of local processing. Simi-
larly, the term second ofR
c
(t)in (6) represents a normalized
storage usage index, and the second constraint of (6) guaran-
tees the total storage consumption of current service caching
strategyQ
## SC
(t)must less than the storage capacities of the
SCceNBs. The objective of the service caching placement is
to minimize the long-term execution time for the EDs as well
as the storage usage for the SCceNBs. Since the objective of
DRL is to maximize reward, the value of long-term reward
should be negatively correlated to the immediate reward as
follows:
## R
long
c
## =max
## ∑
## −R
c
(t),t= 0,αt,2αt,...,T.(8)
For the application partitioning and resource allocation
strategies  (i.e.,  tier  2  in  Fig.  5),  given  the  system  state
## S
n
(t), current service caching placement strategiesQ
## SC
## (t),
## Q
## ED
(t), available communication resourceK(t), available
computation resourceY
n
(t)andX
n
(t)at current decision
periodt, the immediate rewardR
a
(t)of application parti-
tioning and resource allocation can be expressed as follows:
## R
a
## (t) =μ
## 1
## T
exe
## (t)
## T
loc
## (t)
## +μ
## 2
## ∑
## M
m=1
## K
n
m
## (t)
## K(t)
## +μ
## 2
## ∑
l
j=1
e
j
## (t) = 0
## ∑
## Y
i=1
y
i
## (t)
## ,
## (9)
whereμ
## 1
## ,μ
## 2
andμ
## 3
denote weight factors. The first term in
(9) represents a normalized execution time index, as shown
in  (6).  The  second  term  in  (9)  denotes  a  normalized  com-
munication resource usage of SCceNBn, which guarantees
the  number  of  consumed  subcarriers  must  less  than  the
number  of  available  subcarriers  at  decision  periodt.  The
third term in (9) is a normalized computation resource usage
of  SCceNBn,  which  guarantees  the  number  of  occupied
CPUs  must  less  than  the  number  of  available  CPUs  of
SCceNBnat  decision  periodt.  By  leveraging  DQN,  we
can  obtain  an  optimal  policy  to  maximize  the  long-term
reward, the cumulative reward should be negatively written
as follows:
## R
long
a
## =max
## ∑
## −R
a
(t),t= 0,1,2,...,T.(10)
SCceNB	1SCceNB	2SCceNB	3
## Federated	Averaging
## Service	Caching
## Model			Q
## SC
## Final	Model
## Macro	Base
## Station
## Offloading
## Requests
## Offloading
## Requests
## Offloading
## Requests
## Global
## Model
## Global
## Model
## Global
## Model
## Local
## Model
## Local
## Model
## Local
## Model
Figure 6: Federated learning (FL) based model training.
Note that (8) and (10) have a similar composition, but they
operate in different timescale.
At  last,  our  decision  agent  will  output  near-optimal
resource  allocation  strategies,  computation  offloading  de-
cisions  and  service  caching  placement  strategies  to  mini-
mize  the  long-term  cost.  Service  caching  allows  for  a  long
updating interval while computation offloading needs fast
response.
## 5    FEDERATEDLEARNING-BASEDMODELTRAIN-
## ING
For  the  service  caching  placement  agent  of  the  proposed
two-tier  DQN  (i.e.,  tier  1  in  Fig.  5),  it  is  critical  to  predict
the  future  popularity  of  services.  Thus,  the  most  popular
ones can be cached to minimized the long-term reward in
(8). Thus, the controller (i.e., the macro base station in Fig. 2)
collects the service request historyZ
n
(t−αt,t−1)to make
the  prediction.  However,  it  may  bring  a  significant  chal-
lenge: EDs may not trust the controller and thus unwilling
to transmit the information of their offloading requests (i.e.,
most used services).
To this end, we design a federated learning-based model
training method in order to distributively train the service
caching  placement  agent,  as  shown  in  Fig.  6.  Algorithm  1
shows  the  pseudocode  of  the  proposed  algorithm.  Specif-
ically,  at  the  beginning  of  decision  periodt,  all  theN
SCceNBs  firstly  receive  the  global  modelW(t)(i.e.,  DRL
weights) according to their current service placement strat-
egyQ
## SC
(t)from the central controller. Then, the SCceNBs
compute the local modelsW
## 1
(t),W
## 2
(t),...,W
## N
## (t)based
on  their  current  service  requestZ
n
(t),(n=  1,2,...,N).
Next, each SCceNBnuploads their updated model (be writ-
ten asH
n
(t) :=W(t)−W
n
(t))to the central controller.
The controller receives and aggregates the updates, and then
constructs  an  updated  global  modelW(t+ 1)in  the  next
decision  period  by  using  federated  averaging  [9],  [37]  as
follows:

## 10
Algorithm  1The  federated  learning-based  model  training
for service caching placement.
## Initialization:
1:Controller side:
Initialize  the  DRL  model  with  random  weights
W(0)at the beginning of decision periodt= 0.
2:SCceNBs’ side:
Initialize the local DRL model weightsW
n
## (0),(n=
## 1,2,...,N);
DownloadW(0)from   the   controller   and   let
## W
n
(0) =W(0),(n= 1,2,...,N).
Iteration:for each decision periodt= 0toTdo
3:functionFL(Z
n
## (t))
SCceNBs’ side:
## 4:whilet >0do
5:foreach SCceNBn∈Nin paralleldo
6:downloadW(t)from the controller;
7:letW
n
(t) =W(t);
8:train the DRL agent locally withW
n
(t)on the
current service requestsZ
n
## (t);
9:Upload the trained weightsW
n
(t+ 1)to the
controller;
10:end for
Controller side:
11:receive all weightsW
n
## (t)updates;
12:perform federated averaging;
13:broadcast averaged weightsW
n
## (t+ 1);
14:end while
15:end function
W(t+ 1) =W(t) +ψH(t),H(t) :=
## 1
## N
## N
## ∑
n=1
## H
n
## (t),(11)
whereψrepresents the learning rate.
The centralized controller aggregates all updated models
by  utilizing  the  weighted  average  sum.  At  the  same  time,
the controller considers the quantity of each SCceNB’s local
dataset.  The  iteration  repeats  until  it  reaches  to  the  next
service caching placement decision periodt+αt−1. The
controller  generates  a  service  caching  placement  strategy
## Q
## SC
(t+αt)for the next caching placement decision period
t+αtand  broadcasts  the  strategy  to  the  SCceNBs.  Then,
the  SCceNBs  update  their  local  cached  services  according
to  the  received  caching  placement  strategy  and  fetch  the
services from backbone network. At last, the SCceNBs enter
the next decision period and train the fast timescale agents
(as shown in Fig. 5) asynchronously in parallel upon current
system state.
In  addition,  we  use  Asynchronous  Advantage  Actor-
Critic  (A3C)  [38]  to  train  the  agents,  owing  to  its  asyn-
chronous  advantage.  Under  the  field  of  DRL,  A3C  uses
asynchronous multi-threads to train DNN through multiple
agents. The agents are controlled by a global network, can
learn and run asynchronously, thus keep their own network
parameters and the copies of the environment with different
policies.  Each  time  the  agents  first  update  their  own  pa-
rameters  of  the  actor  network  and  the  critic  network  (i.e.,
the local model in Fig. 6), and also a global actor network
and a global critic network (i.e., the global model in Fig. 6).
Then,  they  submit  the  parameters  to  the  global  networks.
At  last,  the  global  network  receives  and  distributes  the
received  parameters.  The  local  and  global  networks  will
converge after multiple iterations. This kind of training has
the  following  advantages:  i)  lower  memory  usage:  since
the  replay  memory  (e.g.,  Q-table)  of  standard  DRL  is  not
needed,  ii)  avoiding  the  correlation:  since  different  agents
will likely experience different states and transitions and iii)
faster and more robust than the traditional DRL approach.
## 6PERFORMANCE EVALUATION
In  this  section,  the  performance  of  the  proposed2Ts-DRL
is  evaluated  through  computer  simulations.  Specifically,
we use MATLAB reinforcement learning toolbox and deep
learning  toolbox  [39]  to  implement  the  (2Ts-DRL)  frame-
work.  First,  we  describe  the  simulation  environment  and
introduce the related benchmark strategies for the proposed
I-UDEC.  Then,  we  compare  the  performance  of  the  pro-
posed2Ts-DRLalgorithm with the benchmark strategies and
discuss simulation results. The values of the parameters are
summarized in Table 2.
## 6.1    Simulation Environment
In  our  simulation,  we  consider  a  UDEC  network  environ-
ment. For the communication resource in the network, we
assume that the bandwidth of each subcarrierBis 15KHz,
and each SCcenNB has 256 subcarriers to be allocated (i.e.,
K= 256). For the computation resource, we assume that the
computation  capacityf
u
(i.e.,  CPU  frequency)  of  a  single
CPU  core  for  the  EDs  is10
## 9
cycles/s,  and  the  number  of
CPU coreX
m
for EDmis uniformly selected from the set
{1,2,4,8}.  Similarly,  let  the  computation  capacityf
s
of  a
single  CPU  core  for  the  SCceNBs  is10
## 9
cycles/s,  and  the
number  of  CPU  coreYfor  the  SCceNBs  is  fixed  to  8.  For
the services required by the EDs, we assume that there are
30 kinds of services (i.e.,Q= 30) and the data size of each
servicec
q
follows the uniform distribution in the range of
[100, 300] M. We also consider a popularity-based caching
placement  policy  [40],  thus  the  request  probability  for  a
serviceq(q∈Q) is:
f(q,δ,Q) =
## 1
q
δ
## Q
## ∑
n=1
## 1
n
δ
## ,
## (12)
whereδrepresents the skewness of the popularity profile.
Afterwards,  we  implemented  our  proposed2Ts-DRL
based  task  execution  scheme  and  compare  it  with  respect
to  the  following  four  task  execution  schemes,  a  resource
allocation strategy and a service caching placement policy,
namely:
•Local Execution Scheme (LES):
Local execution, all the subtasks are locally executed on
the edge devices.
•Edge Execution Scheme (EES):
The EDs offload all their tasks to their nearby SCceNBs
for  edge  processing.  Note  that,  if  the  required  service
for  the  subtaskvof  EDmis  not  cached  in  a  nearby
SCceNBs. EDmprocesses the subtaskvlocally.
•Random Execution Scheme (RES):

## 11
## Table 2: Network Parameters
## Parameter
## Value
## Parameter
## Value
B15KHzμ
## 1
## ,μ
## 2
## ,μ
## 3
## 1/3
## M5ζ
## 1
## ,ζ
## 2
## 1/2
## N15Q30
f
u
## 10
## 8
cycles/s
c
q
## [100, 300]M
f
s
## 10
## 9
cycles/s
## C
s
## 2G
ρ
v
## [4000, 12000]
cpb
d
u,v
## [100, 500] KB
Learning rate0.001
## Discount
factor
## 0.95
## Optimizer
## Adam
## Activation
function
ReLU
## Exploration
rate
## 0.1
Hidden layer
## 3
## 010002000300040005000600070008000900010000
## 0.4
## 0.5
## 0.6
## 0.7
## 0.8
## 0.9
## 1.0
## T
o
t
a
l

## U
t
i
l
i
t
y
## Episode
Tier 1: Offloading and Resource Allocation
## Tier 2: Service Caching Placement
Figure  7:  Convergence  performance  of  the  proposed2Ts-
## DRL.
Represents a random computation offloading strategy,
where  each  subtask  is  randomly  offload  to  SCceNB,
cloud server, a nearby ED, or be executed locally.
•Cloud Execution Scheme (CES):
All the subtasks are offloaded to remote cloud server.
•Fair Resource Allocation strategy (FRAS):
The communication resource (i.e., available subcarriers)
are equally shared by the EDs.
•Popularity-based  Service  Caching  Placement  Policy
## (PSCPP):
The  SCceNBs  always  cache  the  most  popular  services
until reaching to their storage capacityC
s
## .
## 6.2    Simulation Results
Fig.  7  illustrates  the  convergence  performance  for  the2Ts-
DRLalgorithm. Several observations can be made. First, we
can find that the total utility for both of the tiers of the2Ts-
DRLis high at the beginning of the DRL process. The utility
decreases when the number of the episodes increases. Then,
tier 1 of the2Ts-DRLconverges faster than the tier 2 of the
2Ts-DRL, since tier 1 has smaller state and action spaces.
Fig.  8  reports  the  average  long-term  execution  time  of
the  subtasks  under  different  execution  schemes.  Since  re-
source  allocation  strategy  and  service  caching  placement
policy  have  no  impact  on  the  LES,  and  service  caching
placement  policy  has  have  no  impact  on  the  CES.  We
compare the performance of our proposed2Ts-DRLwith the
## 3
## 4
## 5
## 6
## 7
## A
v
e
r
a
g
e

## E
x
e
c
u
t
i
o
n

## T
i
m
e

## (
## S
e
c
o
n
d
## )
## Execution Schemes
## LES
## EES-FRAS-PSCPP
## RES-FRAS-PSCPP
## CES-FRAS
2Ts-DRL
Figure   8:   Task   execution   time   for   different   execution
schemes.
## 2.0
## 2.5
## 3.0
## 3.5
## 4.0
## 4.5
## A
v
e
r
a
g
e

## E
n
e
r
g
y

## C
o
n
s
u
m
p
t
i
o
n

## (
## J
o
u
l
e
## )
## Execution Schemes
## LES
## EES-FRAS-PSCPP
## RES-FRAS-PSCPP
## CES-FRAS
2Ts-DRL
Figure   9:   Energy   consumption   for   different   offloading
schemes when wireless link is intermittent.
benchmark strategies that is illustrated in Fig. 8. Specifically,
EES-FRAS-PSCPP refers to an edge execution scheme with
fair  resource  allocation  strategy  and  popularity-based  ser-
vice  caching  placement  policy.  RES-FRAS-PSCPP  denotes
a  random  execution  scheme  with  fair  resource  allocation
strategy  and  popularity-based  service  caching  placement
policy. CES-FRAS represents a cloud execution scheme with
fair resource allocation strategy when EDs upload tasks to
their nearby SCceNBs. Note that the2Ts-DRLoutperforms
other  execution  schemes  in  execution  time  saving.  In  fact,
our2Ts-DRLcan reduce the task execution time on average
by31.87%,14.96%,27.16%and22.61%compared  to  the
LES,  EES-FRAS-PSCPP,  RES-FRAS-PSCPP  and  CES-FRAS
schemes, respectively.
Fig.  9  illustrates  the  average  energy  consumption  of
the  subtask  execution.  Note  that,  we  only  consider  the
energy  consumption  on  the  edge  devices  and  ignore  the
execution energy consumption on the SCceNBs and remote
cloud  server.  Thus,  CES-FRAS  consumes  the  least  amount
of  energy,  since  all  the  sub-tasks  are  offload  to  the  remote
cloud  server  and  EDs  only  consume  the  energy  for  data
transmission.  However,  due  to  the  long  end-to-end  delay,

## 12
## 12345678910
## 3.0
## 3.5
## 4.0
## 4.5
## 5.0
## 5.5
## 6.0
## 6.5
## 7.0
## 7.5
## A
v
e
r
a
g
e

e
x
e
c
t
i
o
n

t
i
m
e

## (
s
e
c
o
n
d
## )
ED number (M)
2Ts-DRL
## EES-FRAS-PSCPP
## CES-FRAS
## RES-FRAS-PSCPP
## LES
Figure 10: Average task execution time vs. ED densityM.
the  execution  time  is  long  with  respect  to  the2Ts-DRL,  as
shown  in  Fig.  8.  Note  that  our2Ts-DRLoutperforms  EES-
FRAS-PSCPP and RES-FRAS-PSCPP, and achieves25.15%,
17.25%and10.57%energy  reduction  compared  to  the
above execution schemes.
Fig.  10  illustrates  the  average  task  execution  time  for
different ED densityMto evaluate the performance of our
proposal  in  UDEC  scenario.  First  of  all,  our  proposal2Ts-
DRLoutperforms the related benchmark policies in term of
task execution time. Note that the LES has stable task exe-
cution time when the density grows from 1 to 10, since LES
performs  local  execution,  has  no  additional  transmission
delay. The execution time of RES-FRAS-PSCPP, CES-FRAS,
EES-FRAS-PSCPP and our proposed2Ts-DRLincrease when
the  ED  density  grows.  Because  all  the  EDs  within  the
same SCceNB coverage share the limited computation and
communication resources. Thus, the performance of the task
execution  time  declines  as  the  number  of  ED  increases.
However,  the  problem  can  be  solved  by  deploying  more
SCceNBs  at  network  edge,  especially  in  some  hot-spots
areas.  For  our2Ts-DRL,  the  average  task  execution  time
increases dramatically whenM >8. The reason is that each
SCceNB has a limited computation capacity, can serve up to
8 EDs in our simulation. Thus, some of EDs have to perform
LES whenM >8.
In  this  work,  we  utilize  the  cache  hit  probability  as
the performance metric to evaluate our proposed2Ts-DRL.
The metric is the ratio of service cache hits to the number
of  ED’s  service  requests  on  the  cache.  Fig.  11  reports  the
cache  hit  probabilities  for  different  service  caching  place-
ment  policies.  Specifically,  FL  refers  to  the  proposed  fed-
erated  learning-based  model  training  policy.  Centralized
represents a centralized model training policy, which means
that the decision agent use the service requests from the last
1000tdecision  period.  Several  observations  can  be  made.
First of all, PSCPP has a fixed cache hit probability, since all
the  service  have  predefine  popularity  indexes,  and  PSCPP
always cache the most popular services. Then, the Central-
ized has a fixed cache hit probability from decision period 0
to 1000 when the decision agent collects the service requests
from the EDs. The decision agent begins to train the model
## 0500100015002000
## 0.3
## 0.4
## 0.5
## 0.6
## 0.7
## 0.8
## C
a
c
h
e

## H
i
t

## P
r
o
b
a
b
i
l
i
t
y
## Episode
## FL
## Centralized
## PSCPP
Figure   11:   Cache   hit   probabilities   for   different   service
caching placement policies.
## 0.00.10.20.30.40.50.60.70.80.91.0
## 0.2
## 0.3
## 0.4
## 0.5
## 0.6
## 0.7
## C
a
c
h
e

## H
i
t

## P
r
o
b
a
b
i
l
i
t
y
## Popularity Index
## FL
## Centralized
## PSCPP
Figure 12: Cache hit probabilities vs. popularity indexδ.
at decision periodt= 1000, thus the cache hit probability
grows  with  the  number  of  the  episodes  increases.  At  last,
we can find that the cache hit performance of our proposed
FL is near close to the results of Centralized. However, our
proposed federated learning-based model training method
can protect the data privacy (e.g., most used type of services)
for the EDs.
Fig. 12 reports the cache hit probabilities of different ser-
vice caching placement policies under different popularity
indexδ. All the policies have the similar cache hit probabil-
ities  whenδ=  0,  since  the  popularity  profile  is  uniform
over  all  the  services  ifδ=  0.  The  cache  hit  probability
grows withδincreases for the three policies, and DRL based
training  policies  (both  centralized  and  distributed)  always
outperform PSCPP in cache hit probability.
## 7    EXTENSION AND FUTURE WORKS
In this section, we will discuss some potential and interest-
ing research directions to extend this work.

## 13
7.1    Blockchain-enabled I-UDEC
In recent years, blockchain, as the underlying technology of
cryptocurrencies, has been adopted in various applications,
and  attracted  much  attention.  Note  that  our  proposed  I-
UDEC  still  faces  some  challenges,  such  as  decentralized
resource  management  and  security.  Integrating  blockchain
into  I-UDEC  is  synergistically  beneficial  for  the  following
reasons.  First,  security  and  privacy  are  significant  chal-
lenges  to  I-UDEC  due  to  the  interplay  of  heterogeneous
edge nodes (i.e., SCceNBs and edge devices) and the attack
vulnerability  of  the  edge  nodes.  In  this  work,  we  propose
a  federated  learning-based2Ts-DRLalgorithm  for  the  I-
UDEC to guarantee the privacy of edge devices. Note that
the I-UDEC still face the security challenges, such as DDoS
attack  and  packet  saturating.  It  makes  sense  to  integrate
blockchain into I-UDEC, since the integration can i) replace
the expensive key management for multiple communication
protocols, ii) enable easy access for the maintenance of the
distributed  ultra-dense  edge  SCceNBs  of  I-UDEC  and  iii)
provide efficient monitoring in the control plane to prevent
malicious behaviors. Second, in order to tackle the challenge
of resource heterogeneity of I-UDEC network, a distributed
resource  management  scheme  is  required.  It  is  possible  to
build a distributed control at massive SCceNBs by leverag-
ing  blockchain,  since  blockchain  has  the  feature  of  decen-
tralized  control.  The  resource  management  involves  edge
resource borrowing and lending, its pricing based optimiza-
tion  algorithms  will  play  a  key  role  in  resource  overhead
reduction. Specifically, smart contract of blockchain enables
the use of edge resources (i.e., computation, communication
and storage resources) on demand. Because smart contract
can  automatically  run  on-demand  resource  algorithm  for
the computation offloading requirements. Last but not least,
blockchain systems are hungry for hardware resource (e.g.,
computing power), and I-UDEC has rich network resources
at  network  edge.  Thus,  the  deployment  of  the  blockchain
in  the  I-UDEC  is  mutually  beneficial.  The  above  research
directions will be concerned in our future work.
7.2    Personalized   federated   learning-enhanced2Ts-
## DRL
Note that in practical scenarios, SCceNBs in different areas
may  have  different  service  caching  placement  state  (i.e.,
service  popularity  distribution).  As  a  result,  it  is  hard  to
aggregates  the  local  models  with  different  shapes  through
traditional FL. To this end, we can use personalized feder-
ated learning (PFL) [12], [41] to capture the characteristics of
local service popularity and local offloading requirements.
In  PFL,  a  global  model  is  first  trained  by  standard  FL,
then,  each  SCceNB  will  train  a  personalized  model  based
on  the  global  model  information  and  its  own  personal
information. Thus, each SCceNB has a personalized service
caching  model  for  different  EDs  tailored  to  their  compu-
tation offloading requirements. This kind of heterogeneous
service  caching  placement  scenario  will  be  studied  in  our
future work.
## 8    CONCLUSIONS
In  this  article,  a  joint  computation  offloading,  resource  al-
location and service caching placement problem is studied
for  ultra-dense  edge  computing  networks  First,  we  intro-
duced an intelligent ultra-dense edge computing (I-UDEC)
framework  in  5G  ultra-dense  network  environments,  in
order  to  formulate  the  heterogeneous  network  resources
and hybrid computation offloading pattern of UDEC. Then,
in order to minimize the task execution time and network
resource  usage,  we  optimize  the  application  partitioning,
resource  allocation  and  service  caching  placement  in  two
different timescale. To this end, we present a two-timescale
deep  reinforcement  learning  (2Ts-DRL)  approach  to  jointly
optimize the above issues for the I-UDEC. The bottom tier
of  the2Ts-DRLoutputs  delay  sensitive  decisions  in  a  fast
timescale,  whereas  the  top  tier  outputs  delay  insensitive
decision  in  a  slow  timescale.  Last  but  not  least,  we  use  a
FL-based distributed model training method to train the2Ts-
DRLmodel, in order to protect edge users’ sensitive service
request  information.  Experimental  results  corroborate  the
effectiveness  of  both  the2Ts-DRLand  FL  in  the  I-UDEC
framework.
## REFERENCES
[1]ETSI. (2018) Multi-access edge computing (mec). [Online]. Avail-
able:   https://www.etsi.org/technologies-clusters/technologies/
multi-access-edge-computing
[2]X.  Wang,  X.  Li,  S.  Pack,  Z.  Han,  and  V.  C.  M.  Leung,  “Stcs:
Spatial-temporal  collaborative  sampling  in  flow-aware  software
defined  networks,”IEEE Journal on Selected Areas in Communica-
tions, vol. 38, no. 6, pp. 999–1013, 2020.
[3]M. Kamel, W. Hamouda, and A. Youssef, “Ultra-dense networks:
A  survey,”IEEE Communications Surveys Tutorials,  vol.  18,  no.  4,
pp. 2522–2545, Fourthquarter 2016.
[4]H. Guo, J. Liu, and J. Zhang, “Computation offloading for multi-
access  mobile  edge  computing  in  ultra-dense  networks,”IEEE
Communications Magazine, vol. 56, no. 8, pp. 14–19, August 2018.
[5]H. Guo, J. Zhang, J. Liu, H. Zhang, and W. Sun, “Energy-efficient
task  offloading  and  transmit  power  allocation  for  ultra-dense
edge computing,” in2018 IEEE Global Communications Conference
(GLOBECOM), Dec 2018, pp. 1–6.
[6]Y.  Sun,  S.  Zhou,  and  J.  Xu,  “Emm:  Energy-aware  mobility  man-
agement  for  mobile  edge  computing  in  ultra  dense  networks,”
IEEE Journal on Selected Areas in Communications,  vol.  35,  no.  11,
pp. 2637–2646, Nov 2017.
[7]T.  Ouyang,  Z.  Zhou,  and  X.  Chen,  “Follow  me  at  the  edge:
Mobility-aware dynamic service placement for mobile edge com-
puting,”IEEE Journal on Selected Areas in Communications, vol. 36,
no. 10, pp. 2333–2345, 2018.
[8]F.  Rao  and  E.  Bertino,  “Privacy  techniques  for  edge  computing
systems,”Proceedings of the IEEE,  vol.  107,  no.  8,  pp.  1632–1654,
## Aug 2019.
[9]X. Wang, C. Wang, X. Li, V. C. M. Leung, and T. Taleb, “Federated
deep reinforcement learning for internet of things with decentral-
ized cooperative edge caching,”IEEE Internet of Things Journal, pp.
## 1–1, 2020.
[10]  R.  Yang,  F.  R.  Yu,  P.  Si,  Z.  Yang,  and  Y.  Zhang,  “Integrated
blockchain and edge computing systems: A survey, some research
issues and challenges,”IEEE Communications Surveys & Tutorials,
vol. 21, no. 2, pp. 1508–1532, 2019.
[11]  J.  Konecný,  H.  B.  McMahan,  F.  X.  Yu,  P.  Richtárik,  A.  T.  Suresh,
and   D.   Bacon,   “Federated   learning:   Strategies   for   improving
communication   efficiency,”CoRR,   vol.   abs/1610.05492,   2016.
[Online]. Available: http://arxiv.org/abs/1610.05492
[12]  Q. Wu, K. He, and X. Chen, “Personalized federated learning for
intelligent iot applications: A cloud-edge based framework,”IEEE
Open Journal of the Computer Society, vol. 1, pp. 35–44, 2020.
[13]  X.  Wang,  Y.  Han,  C.  Wang,  Q.  Zhao,  X.  Chen,  and  M.  Chen,
“In-edge ai: Intelligentizing mobile edge computing, caching and
communication  by  federated  learning,”IEEE Network,  vol.  33,
no. 5, pp. 156–165, 2019.

## 14
[14]  X. Wang, Y. Han, V. C. M. Leung, D. Niyato, X. Yan, and X. Chen,
“Convergence of edge computing and deep learning: A compre-
hensive survey,”IEEE Communications Surveys & Tutorials, vol. 22,
no. 2, pp. 869–904, 2020.
[15]  E.  Li,  L.  Zeng,  Z.  Zhou,  and  X.  Chen,  “Edge  ai:  On-demand
accelerating deep neural network inference via edge computing,”
IEEE Transactions on Wireless Communications,  vol.  19,  no.  1,  pp.
## 447–457, 2020.
[16]  S.  Luo,  X.  Chen,  Q.  Wu,  Z.  Zhou,  and  S.  Yu,  “Hfel:  Joint  edge
association  and  resource  allocation  for  cost-efficient  hierarchical
federated edge learning,”IEEE Transactions on Wireless Communi-
cations, pp. 1–1, 2020.
[17]  D.  Liu,  X.  Chen,  Z.  Zhou,  and  Q.  Ling,  “Hiertrain:  Fast  hierar-
chical  edge  ai  learning  with  hybrid  parallelism  in  mobile-edge-
cloud computing,”IEEE Open Journal of the Communications Society,
vol. 1, pp. 634–645, 2020.
[18]  X.  Chen,  Q.  Shi,  L.  Yang,  and  J.  Xu,  “Thriftyedge:  Resource-
efficient  edge  computing  for  intelligent  iot  applications,”IEEE
Network, vol. 32, no. 1, pp. 61–65, 2018.
[19]  S.  Wang,  Y.  Wu,  M.  Xia,  R.  Wang,  and  H.  V.  Poor,  “Machine
intelligence  at  the  edge  with  learning  centric  power  allocation,”
IEEE Transactions on Wireless Communications, pp. 1–1, 2020.
## [20]  C.  Liu,  Y.  Cao,  Y.  Luo,  G.  Chen,  V.  Vokkarane,  M.  Yunsheng,
S. Chen, and P. Hou, “A new deep learning-based food recognition
system  for  dietary  assessment  on  an  edge  computing  service
infrastructure,”IEEE Transactions on Services Computing,  vol.  11,
no. 2, pp. 249–261, 2018.
[21]  Y. He, N. Zhao, and H. Yin, “Integrated networking, caching, and
computing for connected vehicles: A deep reinforcement learning
approach,”IEEE Transactions on Vehicular Technology, vol. 67, no. 1,
pp. 44–55, Jan 2018.
[22]  P.  K.  Sharma,  M.  Chen,  and  J.  H.  Park,  “A  software  defined  fog
node based distributed blockchain cloud architecture for iot,”IEEE
Access, vol. 6, pp. 115–124, 2018.
[23]  Y. Huang, J. Zhang, J. Duan, B. Xiao, F. Ye, and Y. Yang, “Resource
allocation  and  consensus  on  edge  blockchain  in  pervasive  edge
computing environments,” in2019 IEEE 39th International Confer-
ence on Distributed Computing Systems (ICDCS),  2019,  pp.  1476–
## 1486.
[24]  (2012)    Distributed    computing,    storage    and    radio    resource
allocation over cooperative femtocells (tropic). [Online]. Available:
http://www.ict-tropic.eu
[25]  P. D. Lorenzo, S. Barbarossa, and S. Sardellitti. Joint optimization
of radio resources and code partitioning in mobile cloud comput-
ing.
[26]  D. Lopez-Perez, A. Valcarce, G. de la Roche, and J. Zhang, “Ofdma
femtocells: A roadmap on interference avoidance,”IEEE Commun.
Mag., vol. 47, no. 9, pp. 41–48, Sep. 2009.
[27]  G. Ku and J. M. Walsh, “Resource allocation and link adaptation
in lte and lte advanced: A tutorial,”IEEE Commun. Surveys Tuts.,
vol. 17, no. 3, pp. 1605–1633, 2015.
[28]  J. Kwak, Y. Kim, J. Lee, and S. Chong, “Dream: Dynamic resource
and  task  allocation  for  energy  minimization  in  mobile  cloud
systems,”IEEE J. Sel. Areas Commun.,  vol.  33,  no.  12,  pp.  2510–
## 2523, Dec. 2015.
[29]  X. Zhou, M. Sun, G. Y. Li, and B. Fred Juang, “Intelligent wireless
communications  enabled  by  cognitive  radio  and  machine  learn-
ing,”China Communications, vol. 15, no. 12, pp. 16–48, 2018.
[30]  Y. Huang, C. Xu, C. Zhang, M. Hua, and Z. Zhang, “An overview
of intelligent wireless communications using deep reinforcement
learning,”Journal of Communications and Information Networks,
vol. 4, no. 2, pp. 15–29, 2019.
[31]  J.  Jiang,  S.  Zhang,  B.  Li,  and  B.  Li,  “Maximized  cellular  traffic
offloading via device-to-device content sharing,”IEEE J. Sel. Areas
Commun., vol. 34, no. 1, pp. 82–91, Jan. 2016.
[32]  M. Chen, M. Dong, and B. Liang, “Resource sharing of a comput-
ing access point for multi-user mobile cloud offloading with delay
constraints,”IEEE Transactions on Mobile Computing, vol. 17, no. 12,
pp. 2868–2881, Dec 2018.
[33]  Z.  Zhou,  X.  Chen,  E.  Li,  L.  Zeng,  K.  Luo,  and  J.  Zhang,  “Edge
intelligence: Paving the last mile of artificial intelligence with edge
computing,”Proceedings of the IEEE, vol. 107, no. 8, pp. 1738–1762,
## Aug 2019.
[34]  E. Cuervo, A. Balasubramanian, D. ki Cho, A. Wolman, S. Saroiu,
R. Chandra, and P. Bahl, “Maui: Making smartphones last longer
with code offload,” inProc. the 8th international conference on Mobile
systems, applications, and services, (MobiSys’10),  ACM,  New  York,
NY, Jun. 2010, pp. 49–62.
[35]  S.  E.  Mahmoodi,  R.  N.  Uma,  and  K.  P.  Subbalakshmi,  “Optimal
joint  scheduling  and  cloud  offloading  for  mobile  applications,”
IEEE Transactions on Cloud Computing,  vol.  7,  no.  2,  pp.  301–313,
## 2019.
[36]  Y. Zhang, D. Niyato, and P. Wang, “Offloading in mobile cloudlet
systems  with intermittent  connectivity,”IEEE Trans. Mobile Com-
put., vol. 14, no. 12, pp. 2516–2529, Feb. 2015.
[37]  V.    Smith,    C.    Chiang,    M.    Sanjabi,    and    A.    S.    Talwalkar,
“Federated multi-task learning,” inAdvances in Neural Information
Processing Systems 30: Annual Conference on Neural Information
Processing Systems 2017, 4-9 December 2017, Long Beach, CA,
USA,  I.  Guyon,  U.  von  Luxburg,  S.  Bengio,  H.  M.  Wallach,
R.  Fergus,  S.  V.  N.  Vishwanathan,  and  R.  Garnett,  Eds.,  2017,
pp. 4424–4434. [Online]. Available: http://papers.nips.cc/paper/
## 7029-federated-multi-task-learning
[38]  Z. Shi, L. Li, Y. Xu, X. Li, W. Chen, and Z. Han, “Content caching
policy  for  5g  network  based  on  asynchronous  advantage  actor-
critic  method,”  in2019 IEEE Global Communications Conference
(GLOBECOM), 2019, pp. 1–6.
[39]  Matlab.  (2020)  Reinforcement  learning  toolbox.  [Online].  Avail-
able:   https://ww2.mathworks.cn/help/reinforcement-learning/
index.html?s_tid=CRUX_lftnav
[40]  S.  T.  ul  Hassan,  M.  Bennis,  P.  H.  J.  Nardelli,  and  M.  Latva-aho,
“Caching  in  wireless  small  cell  networks:  A  storage-bandwidth
tradeoff,”IEEE Wireless Commun. Lett.,  vol.  20,  no.  6,  pp.  1175–
## 1178, Mar. 2016.
[41]  Y. Jiang, J. Konecny, K. Rush, and S. Kannan, “Improving federated
learning personalization via model agnostic meta learning,” 2019.

## 1
Decentralized Inference with Graph Neural
Networks in Wireless Communication Systems
Mengyuan Lee,Student Member, IEEE,Guanding Yu,Senior Member, IEEE,
and Huaiyu Dai,Fellow, IEEE
Abstract—Graph neural network (GNN) is an efficient neural network model for graph data and is widely used in different fields, including
wireless communications. Different from other neural network models, GNN can be implemented in a decentralized manner during the
inference stage with information exchanges among neighbors, making it a potentially powerful tool for decentralized control in wireless
communication systems. The main bottleneck, however, is wireless channel impairments that deteriorate the prediction robustness of
GNN. To overcome this obstacle, we analyze and enhance the robustness of the decentralized GNN during the inference stage in
different wireless communication systems in this paper. Specifically, using a GNN binary classifier as an example, we first develop a
methodology to verify whether the predictions are robust. Then, we analyze the performance of the decentralized GNN binary classifier
in both uncoded and coded wireless communication systems. To remedy imperfect wireless transmission and enhance the prediction
robustness, we further propose novel retransmission mechanisms for the above two communication systems, respectively. Through
simulations on the synthetic graph data, we validate our analysis, verify the effectiveness of the proposed retransmission mechanisms,
and provide some insights for practical implementation.
Index Terms—Machine learning, graph neural network, decentralized algorithm, retransmission, robustness.
## F
## 1    INTRODUCTION
## W
ITHthe  explosion  of  data  traffic  and  the  enhanced
capability of big data processing, the machine learn-
ing (ML) technique has been regarded as a potential enabler
for  the  sixth-generation  (6G)  wireless  communications  [1].
Recently,  a  large  number  of  works  turn  to  various  ML
techniques  to  facilitate  different  applications  in  wireless
communication systems, such as physical layer design [2],
[3],  [4],  [5],  resource  allocation  [6],  [7],  [8],  [9],  [10],  [11],
and networking [12], [13]. In these works, ML is generally
utilized  for  two  purposes.  On  the  one  hand,  it  has  been
employed  as  fast  approximations  of  heavy  computations
in  existing  algorithms.  For  example,  the  authors  in  [7],
[8]  have  made  use  of  the  imitation  learning  technique  to
replace the pruning strategy in the branch-and-bound algo-
rithm,  a  widely-used  algorithm  for  mixed-integer  wireless
resource  allocation  problems  with  exponential  complexity
in  the  worst  case.  On  the  other  hand,  ML  has  also  been
used to develop novel low-complexity heuristic algorithms.
For  example,  the  authors  in  [9]  and  [10]  have  proposed
ML-based  link  scheduling  algorithms  for  device-to-device
networks  by  using  deep  neural  networks  (DNNs)  and  the
•The work of Guanding Yu was supported by the National Key Research
and Development Program of China under Grant 2018YFB1802302. The
work of Huaiyu Dai was supported in part by the US National Science
Foundation under grant CNS-1824518.
•M. Lee is with the College of Information Science and Electronic Engineer-
ing, Zhejiang University, Hangzhou 310027, China, and also with the De-
partment of Electrical and Computer Engineering, North Carolina State
University, Raleigh, NC 27695, USA. e-mail: mengyuan
lee@zju.edu.cn.
•G. Yu is with the College of Information Science and Electronic Engineer-
ing, Zhejiang University, Hangzhou 310027, China. e-mail: yuguand-
ing@zju.edu.cn. (Corresponding author: Guanding Yu)
•H. Dai is with the Department of Electrical and Computer Engineering,
North Carolina State University, Raleigh, NC 27695, USA. e-mail:
hdai@ncsu.edu
graph embedding technique, respectively.
Amongst  other  ML  techniques,  the  graph  neural  net-
work (GNN) recently attracts much attention from both the
academia and the industry. As the name implies, GNN is a
kind of neural network model especially proposed for graph
data  [14],  [15].  It  can  learn  the  representation  of  an  input
graph in the node/graph level via message passing between
nodes.  Because  of  its  satisfactory  performance  and  good
interpretability,  GNN  has  become  a  widely  applied  graph
analytical  tool  in  various  fields,  such  as  computer  vision
[16], traffic engineering [17], and chemical industry [18]. By
observations, GNN has several properties that highly match
with the characteristics/requirements of the applications in
wireless communication systems. First, GNN can efficiently
exploit  the  graph  data  for  different  learning  tasks  while
wireless  networks  can  be  naturally  modeled  as  graphs,
where nodes and edges correspond to wireless devices and
links, respectively. Secondly, GNN can process input graphs
of different sizes. This generalization ability is in accord with
the  dynamic  nature  of  wireless  communication  systems.
Finally, after a well-trained GNN model is obtained
## 1
, it can
be used in a decentralized manner for inference to achieve
decentralized  management/control.  Meanwhile,  decentral-
ized  control  and  resource  management  often  serves  as  an
appealing alternative especially for large-scale wireless com-
munication systems [47], [48], [49], which does not depend
on the centralized controller, and thus avoiding concurrent
communication,  possibly  severe  traffic  jam,  the  computa-
tion  limitation,  low  scalability  and  flexibility,  and  single
- The training process of the GNN can be conducted in either cen-
tralized or decentralized manner by using different training techniques.
Since using a well-trained GNN model, i.e., the inference stage of the
GNN, is the focus of this paper, we assume that a well-trained GNN
model is available throughout this paper.
arXiv:2104.09027v2  [cs.IT]  14 Nov 2021

## 2
point  of  failure.  Note  that  most  standard  neural  networks
widely used in existing works, such as convolutional neural
networks  (CNNs)  and  recurrent  neural  networks  (RNNs),
requires central processing during the inference stage.
To  employ  the  inference  stage  of  a  well-trained  GNN
model  decentrally  in  wireless  communication  systems,  in-
formation  exchanges  among  neighboring  nodes  through
wireless  channels  are  inevitable.  However,  wireless  trans-
mission over noisy and fading channels is generally imper-
fect, which leads to stochastic errors in received signals, and
eventually  decreases  the  prediction  accuracy  and  deterio-
rates  the  robustness  of  the  GNN  model.  This  is  the  main
bottleneck  concerning  decentralized  inference  with  GNN
in  wireless  systems.  Therefore,  the  goal  of  this  paper  is  to
analyze  and  enhance  the  robustness  of  the  decentralized
GNN during the inference stage in different wireless com-
munication systems, making the prediction results not only
accurate but also robust to transmission errors.
## 1.1    Related Work
1.1.1  Related Work in Machine Learning Field
GNNs,  as  the  generalization  of  traditional  DNNs  to  the
graph  data,  inherit  both  advantages  and  disadvantages  of
DNNs.  Specifically,  GNNs  have  powerful  representation
ability, but are vulnerable to adversarial attacks during the
inference  stage
## 2
.  Note  that  adversarial  attacks  refer  to  the
manually designed perturbations on the node/edge features
or  the  topology  of  the  graph  data,  which  aim  at  fooling
GNNs  to  get  incorrect  predictions.  Therefore,  there  exist
a  surge  of  works  in  the  ML  field  about  enhancing  the
robustness of GNNs against adversarial attacks during the
inference stage [19], [20], [21], [22], [23], [24], [25]. Existing
adversarial  defense  methods  can  be  categorized  into  three
types  [19]:  (i)  adversarial  training  that  injects  adversarial
samples into the training set such that the GNN model can
correctly predict the label of testing samples with adversar-
ial  attacks  [20],  [21],  (ii)  adversary  detection  that  explores
the  intrinsic  differences  of  adversarial  edges/nodes  and
then cleans edges/nodes to get correct predictions [22], [23],
and (iii) model improvement that focuses on improving the
GNN model itself to make it robust against the adversarial
attacks  [24],  [25].  There  also  exist  some  works  that  theo-
retically analyze the robustness of GNNs under adversarial
attacks  [26],  [27].  However,  existing  adversarial  attacks  in
literature  are  manually  designed  based  on  certain  criteria,
which  are  quite  different  from  the  random  and  stochastic
errors caused by imperfect wireless transmission. Therefore,
all  aforementioned  works  about  defending  adversarial  at-
tacks may not be directly applied to the decentralized GNN
in  wireless  communication  systems.  This  motivates  us  to
study and enhance the robustness of the decentralized GNN
in wireless communication systems.
1.1.2  Related Work in Wireless Communication Field
In  the  wireless  communication  field,  related  works  can  be
divided  into  two  categories.  The  first  category  of  works
focus  on  using  GNNs  for  different  problems  in  wireless
- Adversarial  attacks  can  also  happen  during  the  training  stage  of
GNNs, which is out of the scope of this paper.
communication systems, such as link scheduling [10], power
allocation   [28],   [29]   and   user   association   [30].   In   these
works, GNNs are generally used in the centralized manner.
Recently,  some  works  have  used  GNNs  for  decentralized
control  [31],  [32],  [33].  However,  they  generally  assume
perfect  information  exchanges  between  nodes.  In  contrast,
the second category of works examine how wireless trans-
mission  affects  ML  performances  [34],  [35],  [36],  [37],  [38],
[39]. To be more specific, they focus on the training process
of ML models and analyze the convergence performance of
training algorithms, such as the stochastic gradient descent
(SGD)  algorithm,  over  noisy  wireless  channels.  Based  on
the  analysis,  resource  management  algorithms  [35],  [36],
learning  parameter  setting  methods  [37],  [38],  as  well  as
scheduling  mechanisms  [39]  are  proposed  to  achieve  dif-
ferent goals, such as trade-off between communication and
computation  resources,  faster  convergence,  or  better  ML
performance. These existing methods are also applicable to
the decentralized training of the GNN in wireless communi-
cation systems. However, the characteristics of the training
and  inference  stages  of  ML  are  very  different.  Specifically,
training  an  ML  model  using  algorithms,  such  as  SGD,  is
a  stochastic  process,  which  is  inherently  tolerant  of  noisy
data. On the contrary, using an ML model for prediction is a
definite process and is more vulnerable to noise. Therefore,
these aforementioned works are not applicable in our con-
sidered problem, which motivates the study in this paper.
1.2    Contributions and Outline
As far as we know, we are among the first to study robust
decentralized inference with GNNs in wireless communica-
tion systems. To summarize, our main contributions are as
follows.
•We formulate and solve a robustness verification problem
to  check  whether  the  predictions  of  the  decentralized
GNN binary classifier in wireless communication systems
are robust.
•We  analyze  the  performance  of  the  decentralized  GNN
binary  classifier  in  both  uncoded  and  coded  communi-
cation  systems  by  examining  the  robustness  verification
problem.
•We develop two novel retransmission mechanisms based
on the combining technique to deal with the impairments
of  wireless  transmission  and  enhance  the  robustness  of
the  decentralized  GNN  binary  classifier  in  uncoded  and
coded communication systems, respectively.
•We   conduct   extensive   simulations   through   which   we
reveal  the  effectiveness  of  our  proposed  retransmission
mechanisms and shed lights on practical implementation.
The  rest  of  this  paper  is  organized  as  follows.  In  Sec-
tion  2,  we  give  a  brief  overview  of  GNNs.  In  Section  3,
we  introduce  the  binary  classification  problem  in  wireless
communication systems and discuss a corresponding GNN
binary classifier as well as its decentralized implementation.
In  Section  4,  we  formulate  and  solve  the  robustness  veri-
fication  problem.  Based  on  this,  we  analyze  and  enhance
the robustness of the decentralized GNN binary classifier in
uncoded  and  coded  communication  systems  in  Sections  5
and  6,  respectively.  Extensive  testing  results  are  presented

## 3
in  Section  7.  Finally,  we  conclude  the  paper  and  provide
directions for future work in Section 8.
## 1.3    Notations
Throughout this paper, vectors are denoted in bold lower-
case letters, such asa, while matrices are denoted in bold
upper-case  letters,  such  asA.  Moreover,  we  usea[i]to
denote  thei-th  entry  in  vectoraandA[i,j]to  denote
the  entry  in  thei-th  row  andj-th  column  of  matrixA.
We  also  useA[i,:]andA[:,j]to  denote  thei-th  row  and
thej-th column inA, respectively. Given two sets,S
## 1
and
## S
## 2
## ,A
## {S
## 1
## ,S
## 2
## }
corresponds to a sliced matrix fromA, which
contains the rows corresponding to the indices inS
## 1
and the
columns  corresponding  to  the  indices  inS
## 2
## .  Furthermore,
given two matricesAandB, if they have the same number
of  rows,  we  can  stack  them  in  column  and  the  column-
stacking result is denoted as[A,B]. Similarly, if they have
the same number of columns, we can stack them in row and
the  row-stacking  result  is  denoted  as[A;B].  For  example,
assuming that the dimensions ofAandBare both2×2,
then we have
## [A,B] =
## [
## A[1,1],  A[1,2],  B[1,1],  B[1,2]
## A[2,1],  A[2,2],  B[2,1],  B[2,2]
## ]
## ,
## [A;B] =
## 
## 
## 
## A[1,1],  A[1,2]
## A[2,1],  A[2,2]
## B[1,1],  B[1,2]
## B[2,1],  B[2,2]
## 
## 
## 
## .
## 2    OVERVIEW OFGRAPHNEURALNETWORKS
GNNs, to some extent, are inspired by the success of CNNs
that  reduce  the  number  of  parameters  in  fully-connected
DNNs  with  convolution  filters.  However,  the  convolution
operation  in  CNNs  only  works  for  grid-like  image  data
over the Euclidean space. Therefore, GNNs are proposed by
redefining  the  convolution  operation  for  graphs  [14],  [15].
To  discuss  the  typical  architecture  of  GNNs,  we  consider
a  graphG(V,E)with  the  node  setVand  the  edge  setE.
The  goal  of  GNNs  is  to  learn  a  state  embedding  vector
h
v
## ∈R
## D
for each nodev∈Vby taking the graph adjacency
matrix,  node  features,  and  edge  features  (if  available)  as
inputs. Note thatDis a hyperparameter called hidden state
dimension  whose  value  is  manually  set.  Then  the  state
embedding  vectorh
v
is  used  to  generate  the  output  of
nodev,  i.e.,o
v
.  Generally,  a  GNN  is  constructed  with  a
sequence  ofKlayers.  In  thek-th  layer,  the  hidden  state
of nodev, denoted ash
## (k)
v
, is first updated by collecting the
neighborhood information as follows
h
## (k)
v
## =f
## (k)
t
## (x
v
## ,x
co[v]
## ,x
ne[v]
## ,h
## (k−1)
ne[v]
## ;θ
## (k)
t
## ),(1)
wheref
## (k)
t
is  called  the  local  transition  function  in  thek-
th layer. Note thatf
## (k)
t
is the same for all nodes inVand
generally realized through a multi-layer perception (MLP),
whose learning parameters are denoted asθ
## (k)
t
## . Meanwhile,
x
v
## ,x
co[v]
## ,x
ne[v]
are the features of nodev, its edges, and
its neighbors, respectively. Also,h
## (k−1)
ne[v]
denotes the hidden
states  of  the  neighbors  of  nodevin  the(k−1)-th  layer.
After  the  update  in  (1),  the  output  of  nodevin  thek-th
layer, denoted aso
## (k)
v
, is computed as
o
## (k)
v
## =f
## (k)
o
## (x
v
## ,h
## (k)
v
## ;θ
## (k)
o
## ),(2)
wheref
## (k)
o
is  called  the  local  output  function  in  thek-
th  layer,  which  defines  how  the  output  of  each  node  is
produced.  Similar  tof
## (k)
t
## ,f
## (k)
o
is  again  the  same  for  all
nodes  inVand  generally  realized  through  an  MLP  with
learning parameters,θ
## (k)
o
## 3
## .
As mentioned above, GNN has many special properties
that match the characteristics and requirements of wireless
communication systems. One important property is that the
inference  stage of  the  GNN can  be  naturally implemented
in a decentralized manner. Specifically, the operations in (1)
and (2) only need the information of nodev(x
v
## ,x
co[v]
, and
h
## (k)
v
) and its one-hop neighbors (x
ne[v]
andh
## (k−1)
ne[v]
), where
the one-hop neighbors’ information can be obtained by local
information exchanges. In other words, operations in each
layer  of  the  GNN  are  entirely  local.  However,  in  wireless
communication systems, the information exchanges among
neighbors  are  achieved  through  noisy  and  fading  chan-
nels,  whose  impairments  lead  to  imperfect  transmission
and  deteriorate  the  robustness  of  decentralized  predicted
results.  This  is  the  main  bottleneck  for  the  decentralized
inference  with  the  GNN.  Analyzing  the  performance  of
the decentralized GNN in different wireless communication
systems  and  overcoming  the  above  obstacles  to  achieve
robust predictions are the focus of this paper.
## 3    SYSTEMMODEL ANDGNN BINARYCLASSIFIER
For  simplicity,  we  focus  on  a  decentralized  GNN  binary
classifier in the subsequent discussion of this paper
## 4
. In this
section, we first introduce the binary classification problem
in  wireless  communication  systems.  Then,  we  discuss  the
architecture of a GNN binary classifier for this problem as
well  as  its  decentralized  implementation  in  wireless  com-
munication systems.
## 3.1    Binary Classification Problem
As  shown  in  Fig.  1,  we  consider  a  binary  classification
problem in the wireless communication system that can be
widely  found  in  literature  [6],  [9],  [10],  [49]  and  modeled
as  a  graphG(V,E),  with  the  node  setVand  the  edge
setE.  Specifically,  this  system  hasNnodes.  These  nodes
can be base stations, access points, edge servers, or mobile
devices  according  to  specific  applications.  To  enable  local
computation, we assume that each device is equipped with
sufficient storage and computing capability. Meanwhile, two
nodes are neighbors and connected by an edge if they can
communicate  with  each  other  through  the  wireless  chan-
nel.  In  this  paper,  we  assume  that  each  node  knows  its
neighbors in the system, which can be achieved by neighbor
discovery algorithms such as [50]. Moreover, each node in
Vcan  be  classified  into  two  classes  and  correspondingly
labeled  as  1  or  -1.  The  label  refers  to  binary  indicators
- Eq.  (1)  and  (2)  are  general  formulas  of  the  local  transition  and
output  functions.  The  specific  design  of  these  two  functions  can  be
different in various GNN models by omitting some input components,
adding  extra  components,  choosing  different  techniques  to  combine
input components, or selecting different MLP structures.
- The  proposed  analysis  and  retransmission  mechanism  can  be
generalized  to  more  complicated  problems  by  modifying  the  GNN
structure  and  the  formulation  of  the  robustness  verification  problem
accordingly.

## 4
WirelessChannel
## Graph
## Representation
CorrespondingGraph 퐺(풱,ℰ)Wireless CommunicationSystem
Fig. 1. A general wireless communication system withN= 6nodes and
its corresponding graph model.
in  wireless  communication  systems,  such  as  the  power
allocation  indicator  in  the  power  control  problem  [6],  the
link  activation  indicator  in  the  wireless  link  scheduling
problem  [9],  and  the  subcarrier  assignment  indicator  for
the subcarrier assignment problem [49]. Furthermore, each
nodev∈Vkeeps a vector that includes the needed internal
characteristics for the classification task, such as the transmit
power limit or the QoS requirement for the power control
problem [6]. For the sake of storage and digital communi-
cation,  this  vector  is  quantized  into  a  binary  node  feature
vector,x
v
## ∈ {0,1}
p
,  wherepis  called  the  node  feature
dimension and is manually set based on the requirements of
the quantization precision. In this paper, we do not take the
detailed quantization process into consideration and assume
thatx
v
is already available at each node.
## 3.2    Wireless Communication Model
Assume that nodevand nodeuare neighbors. Then, when
nodeutransmits ap-bit signalx
u
to nodev, the transmis-
sion  takesptime  slots  that  is  defined  as  a  symbol  block.
Furthermore, we assume that the transmission ofx
u
is not
only  contaminated  by  the  additive  white  Gaussian  noise
(AWGN)  that  is  independent  and  identically  distributed
(i.i.d.)  over  different  time  slots,  but  also  impaired  by  the
pathloss,  the  shadowing,  and  the  block-Rayleigh  fading,
which indicates that the channel gain remains static within
a symbol block but is i.i.d over different blocks. According
to [39], we further assume that the receivervcan estimate
the signal-to-interference-plus-noise ratio (SINR)γ
vu
of the
received signal from each neighboru∈N(v).
Two  kinds  of  communication  systems,  uncoded  and
coded communication systems, are considered in this paper.
If the transmitted signal from nodeu, i.e.,x
u
, is uncoded,
nodevcan useγ
vu
to estimate the bit error rate (BER),
vu
, of
the received signal. On the other hand, ifx
u
is coded before
transmission, we assume that it can be correctly decoded by
nodeviflog(1 +γ
vu
## )≥R
u
, whereR
u
is the preset transmit
data rate of nodeu. Otherwise, the received signal is said to
be in outage and the whole packet will be discarded.
3.3    Architecture of GNN Binary Classifier
The  aforementioned  binary  classification  problem  can  be
solved  by  a  GNN  binary  classifier.  The  operations  of  the
GNN binary classifier are as follows. First, the hidden states
of all nodes are updated as
## H=σ
## (r)
## (
## ˆ
AXθ),F(
## ˆ
A,X;θ),(3)
whereX∈ {0,1}
## N×p
is the node feature matrix, which is
obtained  by  row-stacking  node  features  of  all  nodes  inV.
Also,θ∈R
p×D
is the matrix of learning parameters,σ
## (r)
## (·)
is the ReLU function, andH∈R
## N×D
is the embedding out-
put matrix that is obtained by row-stacking the embedding
output vectors of all nodes, i.e.,{h
v
,∀v∈V}. Furthermore,
## ˆ
## A∈R
## N×N
is  called  graph  filter,  which  defines  how  to
integrate neighborhood information. It is generally a variant
of  the  graph  adjacency  matrixA∈ {0,1}
## N×N
.  There  are
three popular graph filters for GNNs as follows
•Unnormalized graph filters[40]:
## ˆ
## A=A+I
## N
, where
## I
## N
is the identity matrix.
•Normalized graph filters[41]:
## ˆ
## A=D
## −1/2
## AD
## −1/2
## +
## I
## N
, whereDis the degree matrix.
•Random walk graph filters[42]:
## ˆ
## A=D
## −1
## A+I
## N
## .
As mentioned in Section 3.1, the neighborhood information
is available for each node. Therefore, the needed graph filter
information can be assumed to be available for each node as
well.
After the operation in (3), the hidden states of all nodes
are input  into a fully-connected layer  for binary classifica-
tion. The specific operation is given by
y=σ
## (s)
(Hw+b),G(H;w,b),(4)
wherey∈[0,1]
## N
is  the  predicted  output  vector  of  all
nodes,  with  each  entry  indicating  the  probability  that  the
corresponding  node  is  labeled  as  1.  Also,σ
## (s)
(·)is  the
sigmoid function,w∈R
## D
is the vector of learning weights,
andbis the bias. We useW={θ,w,b}to denote the set of
all learning parameters in the GNN binary classifier.
Based  on  the  predicted  outputy,  we  can  get  the  pre-
dicted  binary  label  vector  of  all  nodes  that  is  denoted  as
c∈{−1,1}
## N
as
c=sgn(y−0.5).(5)
By integrating the operations in (3), (4), and (5), operations
of the GNN binary classifier can be overall denoted as
c=J(
## ˆ
## A,X;W).(6)
3.4    Decentralized Implementation of GNN Binary Clas-
sifier
As mentioned above, decentralized management/control is
preferred in wireless communication systems. Therefore, in
this  part,  we  discuss  the  decentralized  implementation  of
the  above  GNN  binary  classifier  in  the  wireless  commu-
nication  system.  As  a  premise,  we  assume  that  the  GNN
binary classifier is already well-trained and each nodev∈V
keeps  a  copy  of  it,  i.e.J(·,·;W),  which  indicates  that  the
operations and parameters of the GNN model are available
at  each  node.  In  the  remaining  part  of  this  subsection,  we
introduce how each node usesJ(·,·;W)to predict its label
in a decentralized manner.
Note  that  the  operations  (3)-(5)  of  the  GNN  binary
classifier  introduced  in  the  previous  subsection  are  given
in  the  centralized  manner,  where  the  graph  filter
## ˆ
## Aand
the  node  feature  matrixXof  all  the  nodes  are  needed.
To better illustrate the decentralized implementation of this
GNN binary classifier, we need to manifest the operations in
(3)-(5) for each single nodev∈V. First, we denote the set of
one-hop neighbors of nodevasN(v). We further define the
sliced  graph  filter,ˆa
v
## ∈R
1×|N(v)|
,  asˆa
v
## =
## ˆ
## A[v,:]
{N(v)}
## ,
which  keeps  the  graph  filter  entries  needed  by  nodev

## 5
to  integrate  information  from  its  neighbors.  Similarly,  we
define the sliced node feature matrix,X
v
## ∈ {0,1}
|N(v)|×p
## ,
asX
v
## =X
{N(v),:}
,  which  contains  the  node  features  of
nodes  inN(v),  i.e.,{x
u
,∀u∈N(v)}.  With  these  newly
defined notations, the operations in (3)-(5) can be rewritten
for nodevas
h
v
=F([ˆa
v
## ,ˆa
v
## ],[X
v
## ;x
v
## ];θ)
## =σ
## (r)
## ([ˆa
v
## ,ˆa
v
## ][X
v
## ;x
v
## ]θ)
## =σ
## (r)
## (ˆa
v
x
v
θ+ˆa
v
## X
v
θ),
## (7)
y
v
=G(h
v
## ;w,b) =σ
## (s)
## (h
v
w+b),(8)
c
v
## =sgn(y
v
## −0.5),(9)
whereˆa
v
## =
## ˆ
## A[v,v],h
v
## ∈R
## 1×D
is  the  embedding  output
vector  of  nodev,y
v
∈[0,1]is  the  predicted  output  value
of nodev, andc
v
∈ {−1,1}is the binary predicted label of
nodev. Thus, the overall operations at nodevis given by
c
v
=J([ˆa
v
## ,ˆa
v
## ],[X
v
## ;x
v
## ];W).(10)
From (10), the graph filter information, the node feature
x
v
,  and  the  neighbors’  node  featuresX
v
## ={x
u
## ,∀u∈
N(v)}are needed for nodevto get its predicted label. As
mentioned  above,  the  graph  filter  information  andx
v
are
already available at nodev. Given that{x
u
,∀u∈N(v)}can
be  obtained  by  information  exchanges  with  its  neighbors,
the  central  unit  is  not  needed  and  nodevcan  obtain  its
predicted label in a decentralized manner.
The  specific  process  of  the  decentralized  prediction  for
each nodev∈Vis as follows. First, nodevsends transmis-
sion  requests  to  each  nodeuinN(v).  After  receiving  the
request from nodev, each nodeuinN(v)transmits its node
featurex
u
to  nodevthrough  wireless  channels  as  shown
in  Fig.  1.  Given  thatx
u
is  binary  and  has  a  length  ofp,
we utilize the binary phase shift keying (BPSK) modulation
and  the  transmission  ofx
u
takesptime  slots  or  a  symbol
block. We denote the signal received by nodevfrom nodeu
asˆx
vu
,  whose  SINR  is  denoted  asγ
vu
.  Due  to  imperfect
wireless  transmission,ˆx
vu
is  generally  not  equal  tox
u
## .
By  row  stackingˆx
vu
for  all  nodes  inN(v),  nodevgets
an  estimated  sliced  node  feature  matrix,
## ˆ
## X
v
.  Then  node
vinputs  the  graph  filter  information,x
v
,  and
## ˆ
## X
v
into  its
local  GNN  copyJ(·,·;W).  By  the  operations  in  (10),  the
decentrally predicted label of nodevis finally obtained as
## ˆc
v
=J([ˆa
v
## ,ˆa
v
## ],[
## ˆ
## X
v
## ;x
v
## ];W).
## 4    ROBUSTNESSVERIFICATIONPROBLEM
As mentioned above, the received sliced node feature ma-
trix,
## ˆ
## X
v
, is generally not equal to the true node feature ma-
trix,X
v
, due to imperfect wireless transmission. It indicates
a  possibility  that  the  predicted  label  of  nodev,ˆc
v
,  is  not
robust.  Therefore,  we  need  to  develop  a  methodology  to
verify  whether  a  predicted  label  is  robust  before  studying
the performance of the decentralized GNN binary classifier
in wireless communication systems. To this end, we investi-
gate the robustness verification problem in this section.
## 4.1    Problem Formulation
Given thatX
v
andc
v
are not available during the inference
stage, we cannot directly compareˆc
v
withc
v
for robustness
verification. However, for each received signalˆx
vu
, its SINR
is available at nodev, based on which the possible number
of errors inˆx
vu
can be estimated. Therefore, we introduce a
new vector,q
v
## = [q
vu
,∀u∈N(v)], as the local error bound
vector of nodev, where each entryq
vu
represents the maxi-
mum number of tolerable errors inˆx
vu
. Obviously, the value
ofq
v
is highly related to the specific communication model.
In  the  remaining  part  of  this  section,  we  assume  that  the
value ofq
v
is available and more details about estimating
the  value  ofq
v
will  be  discussed  in  Section  5.  Under  this
assumption,  it  is  obvious  that  the  true  sliced  node  feature
matrix,X
v
, must satisfy the following constraints
## {
## ||X
v
## [u,:]−
## ˆ
## X
v
## [u,:]||
## 0
## ≤q
vu
,∀u∈N(v),
## X
v
[u,j]∈{0,1},∀u∈N(v),j∈{1,2,..,p},
## (11)
where|| · ||
## 0
means  the  L0  norm  of  the  input  vector.
Therefore,  we  can  search  all  possible  matrices  satisfying
constraints  in  (11),  and  then  pass  them  through  the  GNN
model. If the predicted labels with all possible matrices are
always the same asˆc
v
, then the true predicted labelc
v
must
be equal toˆc
v
. In this sense,ˆc
v
is considered robust.
Accordingly, the robustness verification problem
## 5
can be
formulated as follows
z(q
v
## ,
## ˆ
## X
v
## ),min
## ̃
## X
v
## ˆc
v
## J([ˆa
v
## ,ˆa
v
## ],[
## ̃
## X
v
## ;x
v
## ];W),(12)
subject to
## ||
## ̃
## X
v
## [u,:]−
## ˆ
## X
v
## [u,:]||
## 0
## ≤q
vu
,∀u∈N(v),(12a)
## ̃
## X
v
[u,j]∈{0,1},∀u∈N(v),j∈{1,2,..,p},(12b)
where
## ̃
## X
v
is the optimization variable. Ifz(q
v
## ,
## ˆ
## X
v
)>0, the
predicted labelˆc
v
is robust.
## Remark 1: Ifz(q
v
## ,
## ˆ
## X
v
)>0,J([ˆa
v
## ,ˆa
v
## ],[
## ̃
## X
v
## ;x
v
];W)always
has the  same sign asˆc
v
and is  also equal toˆc
v
due to  the
fact that the predicted label can only be 1 or -1.
## 4.2    Problem Transformation
Obviously, Problem (12) is intractable for two main reasons.
On the one hand, it is a combinatorial optimization problem
due to the constraint (12b). On the other hand, even if we
relax the binary variables into continuous ones in[0,1], the
optimization problem is still non-convex due to non-linear
activation  functions  in  the  GNN  binary  classifier,  i.e.,  the
ReLU function and the sigmoid function. In this subsection,
we transform Problem (12) into a more tractable form with
different approximation and relaxation techniques.
4.2.1  Transformation on Sigmoid Function
According  to  the  definition  of  the  sigmoid  function  and
the binary label transformation rule, the predicted labelc
v
always has the same sign as(h
v
w+b). Therefore, Problem
(12) can be simplified as
## ˆz(q
v
## ,
## ˆ
## X
v
## ),min
## {
## ̃
## X
v
## ,h
v
## }
## ˆc
v
## (h
v
w+b),(13)
subject to (12a), (12b), and
h
v
## =σ
## (r)
## (ˆa
v
x
v
θ+ˆa
v
## ̃
## X
v
θ),(13a)
- The proposed “robustness verification problem” does not belong
to the robust optimization field, where the objective and constraints are
uncertain [43].

## 6
where  the  non-linear  sigmoid  function  is  removed.  Obvi-
ously,ˆz(q
v
## ,
## ˆ
## X
v
)always  has  the  same  sign  asz(q
v
## ,
## ˆ
## X
v
## ).
Therefore, by solving problem (13), we can also verify that
the predicted labelˆc
v
is robust ifˆz(q
v
## ,
## ˆ
## X
v
## )>0.
4.2.2  Approximation on ReLU Function
To  deal  with  the  non-linearity  brought  by  the  ReLU  func-
tion, we adopt the linear approximation of the ReLU func-
tion proposed in [44].
First, we denote the input to the ReLU function in (13a)
as
## ˆ
h
v
and rewrite (13a) into
## ˆ
h
v
## = ˆa
v
x
v
θ+ˆa
v
## ̃
## X
v
θ,(14)
h
v
## =σ
## (r)
## (
## ˆ
h
v
## ).(15)
Then we try to bound the value of each entry
## ˆ
h
v
[i]in vector
## ˆ
h
v
. Specifically, for
## ˆ
h
v
[i], we can find its upper bound,u
v
## [i],
according to [26] as
u
v
## [i] = (ˆa
v
x
v
θ)[i]+(ˆa
v
## ˆ
## X
v
θ)[i]+
## ∑
u∈N(v)
q
vu
## ∑
k=1
## ˆa
v
## [u]ˆu
v
## [u,i,k],
## (16)
## ˆu
v
## [u,i,k] =k-th
largest{(1−
## ˆ
## X
v
## [u,:])[θ[:,i]]
## +
## +
## ˆ
## X
v
## [u,:][θ[:,i]]
## −
## },
## (17)
wherek-th
largest(·)is  a  function  that  can  find  thek-th
largest  entry  in  the  input  vector,denotes  element-wise
product,[x]
## +
=  max{x,0},  and[x]
## −
## =−min{x,0}.  The
first  two  terms  in  (16)  correspond  to  the  value  of
## ˆ
h
v
## [i]if
## ̃
## X
v
## =
## ˆ
## X
v
.  Meanwhile,  the  last  term  in  (16)  denotes  the
maximal increase on the value of
## ˆ
h
v
[i]for any feasible
## ̃
## X
v
constrained by (12a) and (12b), which can be explained as
follows. First, the value of
## ˆ
h
v
[i]depends on the aggregation
over all neighbors, which accounts for the summation over
u∈N(v).  Moreover,  for  each  neighboruand  each  bit
## ˆ
## X
v
## [u,j]in
## ˆ
## X
v
[u,:],  if  (i)
## ˆ
## X
v
[u,j]  =  0andθ[j,i]>0,  or
## (ii)
## ˆ
## X
v
[u,j] = 1andθ[j,i]<0, flipping
## ˆ
## X
v
[u,j]brings an
increase on
## ˆ
h
v
[i]. These two conditions can be overall writ-
ten as(1−
## ˆ
## X
v
## [u,:])[θ[:,i]]
## +
## +
## ˆ
## X
v
## [u,:][θ[:,i]]
## −
, which
appears as the input ofk-th
largest(·)in (17). According to
the constraint (12a), we can at most flipq
vu
bits in
## ˆ
## X
v
## [u,:].
Therefore, we pick the top-q
vu
possible increase to get the
upper  bound,  which  accounts  for  the  summation  overk.
Based on the analysis in [26], the upper boundu
v
## [i]defined
in  (16)  and  (17)  is  the  tightest  under  constraints  (12a)  and
(12b). Similarly, we can also find the tightest lower bound,
l[i], for
## ˆ
h
v
## [i]as
l
v
## [i] = (ˆa
v
x
v
θ)[i] + (ˆa
v
## X
v
θ)[i]−
## ∑
u∈N(v)
q
vu
## ∑
k=1
## ˆa
v
## [u]
## ˆ
l
v
## [u,i,k],
## (18)
## ˆ
l
v
[u,i,k] =k-thlargest{(1−X
v
## [u,:])[θ[:,i]]
## −
## +X
v
## [u,:][θ[:,i]]
## +
## }.
## (19)
After  bounding
## ˆ
h
v
## [i]asl
v
## [i]≤
## ˆ
h
v
## [i]≤u
v
[i],  we  can
rewrite or approximate the ReLU function in (15) based on
the signs ofl
v
## [i]andu
v
[i]. Specifically, ifu
v
## [i]andl
v
## [i]have
the same signs, say0<l
v
## [i]<u
v
## [i]orl
v
## [i]<u
v
[i]<0, the
ReLU function is reduced into the following linear functions
h
v
## [i] =
## ˆ
h
v
[i],i∈I
## +
v
## ,h
v
[i] = 0,i∈I
## −
v
## ,(20)
## 풉
## "
## #
## [푖]
## 풉
## #
## [푖]
## 풖
## #
## [푖]푙
## #
## [푖]
## 45°
(a)  ReLU function.
## 풉
## "
## #
## [푖]
## 풉
## #
## [푖]
## 풖
## #
## [푖]푙
## #
## [푖]
## 45°
## Convex
## Envelope
(b)  Convex envelope.
Fig. 2. Illustration of the ReLU function’s convex envelope.
whereI
## +
v
andI
## −
v
are  the  index  sets  of  the  entries  in
## ˆ
h
v
whose upper and lower bounds are both larger or smaller
than 0, respectively. On the other hand, ifl
v
## [i]<0<u
v
## [i],
the  ReLU  function  cannot  be  directly  simplified.  To  avoid
the non-linearity, we can replace it with its convex envelope
proposed in [44] and the operationh
v
## [i] =σ
## (r)
## (
## ˆ
h
v
## [i])can
be approximated as
## 
## 
## 
h
v
## [i]≥
## ˆ
h
v
## [i],
h
v
[i]≥0,i∈I
v
## ,
h
v
## [i](u
v
## [i]−l
v
## [i])≤u
v
## [i](
## ˆ
h
v
## [i]−l
v
## [i]),
## (21)
whereI
v
is the index set of the entries in
## ˆ
h
v
whose upper
and lower bounds differ in signs. A graphical illustration of
the ReLU function’s convex envelope can be found in Fig. 2.
Based on the linear approximations in (20) and (21) for
the ReLU function, Problem (13) can be transformed into
## ̃z(q
v
## ,
## ˆ
## X
v
## ),min
## {
## ̃
## X
v
## ,h
v
## ,
## ˆ
h
v
## }
## ˆc
v
## (h
v
w+b),(22)
subject to (12a), (12b),(14), (20), and (21).
By  observation,  the  feasible  region  of  Problem  (13)  is
a  subset  of  that  of  Problem  (22),  which  indicates  that  the
minimum of the objective function in Problem (22) is a lower
bound of that in Problem (13), i.e., ̃z(q
v
## ,
## ˆ
## X
v
## )≤ˆz(q
v
## ,
## ˆ
## X
v
## ).
## If ̃z(q
v
## ,
## ˆ
## X
v
)>0, thenˆz(q
v
## ,
## ˆ
## X
v
)>0. Therefore, by solving
problem (22), we can also verify that the predicted labelˆc
v
is robust if ̃z(q
v
## ,
## ˆ
## X
v
## )>0.
4.2.3  Relaxation on Binary Variables
Up  to  this  point,  Problem  (22)  is  still  intractable  because
## ̃
## X
v
is binary (see Eq. (12b)). Therefore, we relax it into the
continuous variable between 0 and 1. Then Problem (22) is
further relaxed as
## ̄z(q
v
## ,
## ˆ
## X
v
## ),min
## {
## ̃
## X
v
## ,h
v
## ,
## ˆ
h
v
## }
## ˆc
v
## (h
v
w+b),(23)
subject to (14), (20), (21),
## ||
## ̃
## X
v
## [u,:]−
## ˆ
## X
v
## [u,:]||
## 1
## ≤q
vu
,∀u∈N(v),(23a)
## ̃
## X
v
[u,j]∈[0,1],∀u∈N(v),j∈{1,2,..,p},(23b)
where||·||
## 1
means  the  L1  norm  of  the  input  vector.  It  is
obvious that Problem (23) is a linear programming problem,
and  the  minimum  of  whose  objective  function  is  a  lower
bound of that of Problem (22), i.e., ̄z(q
v
## ,
## ˆ
## X
v
## )≤ ̃z(q
v
## ,
## ˆ
## X
v
## ).
Therefore, the predicted labelˆc
v
is robust if ̄z(q
v
## ,
## ˆ
## X
v
## )>0.
Note that the solution to Problem (23) is not equivalent to
the  original  problem  (12).  However,  we  only  focus  on  the
sign instead of the value of the objective function. Therefore,
the above series of approximation and relaxation meet our
needs.  By  solving  Problem  (23),  we  will  be  able  to  rule
out any non-robust predicted labels and thus guarantee ro-

## 7
bust predictions of the decentralized GNN binary classifier,
which accords with the goal of this paper. In the following,
we will solve Problem (23).
4.3    Dual Problem and Feasible Solution
As mentioned above, Problem (23) is a linear programming
problem.  Therefore,  we  can  use  duality  theory  to  solve  it.
Specifically, the dual problem of Problem (23) is given by
max
## {φ
v
## ,β
v
## }
## −
## D
## ∑
i=1
α
v
## [i](ˆa
v
x
v
θ)[i]−tr[X
## T
v
## (ˆa
## T
v
α
v
θ
## T
## )]
## −||Ω
v
## ||
## 1
## −
## ∑
u∈N(v)
q
vu
β
v
## [u] +const,
## (24)
subject to
φ
v
## ∈[0,1]
## D
## ,β
v
## ∈R
|N(v)|
## ,β
v
## 0,(24a)
## Ω
v
[u,j] = max{ε
v
## [u,j]−β
v
## [u],0},
∀u∈N(v),j∈{1,2,..,p},(24b)
ε
v
## [u,j] = (1−
## ˆ
## X
v
## [u,j])[(ˆa
## T
v
α
v
θ
## T
## )[u,j]]
## +
## +
## ˆ
## X
v
## [u,j][(ˆa
## T
v
α
v
θ
## T
## )[u,j]]
## −
,∀u∈N(v),j∈{1,2,..,p},
## (24c)
α
v
[i] = 0,∀i∈I
## −
v
## ,α
v
## [i] = (−ˆc
v
w
## T
)[i],∀i∈I
## +
v
## ,(24d)
α
v
## [i] =
u
v
## [i]
u
v
## [i]−l
v
## [i]
## [ˆc
v
w[i]]
## −
## −φ
v
## [i][ˆc
v
w[i]]
## +
,∀i∈I
v
## ,
## (24e)
const=c
v
b+
## ∑
i∈I
v
u
v
## [i]l
v
## [i]
u
v
## [i]−l
v
## [i]
## [c
v
w[i]]
## −
## ,(24f)
where tr(·)indicates the trace of the input matrix. The proof
is available in Appendix A.
Note that the above dual problem has the similar form
to the problems in [26] and [44]. Following these two works,
we can easily find a good suboptimal solution for Problem
(24). As mentioned above, since we only focus on whether
the  objective  function  in  Problem  (24)  is  positive,  it  is  not
necessary to get its actual value. Therefore, instead of opti-
mizing over all possible values ofφ
v
, we can setφ
v
as
φ
v
## [i] =
## {
u
v
## [i]
u
v
## [i]−l
v
## [i]
,∀i∈I
v
## ,
## 0,otherwise.
## (25)
According  to  the  simulation  results  in  [26],  the  choice  in
(25) is a good suboptimal solution of the original problem
(12) and can efficiently help us verify the robustness of the
predicted labels. After the value ofφ
v
is fixed,α
v
## ,ε
v
, and
tr[X
## T
v
## (ˆa
## T
v
α
v
θ
## T
)]all become constant. Then, Problem (24) is
rewritten as
max
β
v
## 0
## −||Ω
v
## ||
## 1
## −
## ∑
u∈N(v)
q
vu
β
v
## [u] +const,(26)
subject to
## Ω
v
[u,j] = max{ε
v
## [u,j]−β
v
## [u],0},
∀u∈N(v),j∈{1,2,..,p},(26a)
const=c
v
b+
## ∑
i∈I
v
u
v
## [i]l
v
## [i]
u
v
## [i]−l
v
## [i]
## [c
v
w[i]]
## −
## −
## D
## ∑
i=1
α
v
## [i](ˆa
v
x
v
θ)[i]−tr[X
## T
v
## (ˆa
## T
v
α
v
θ
## T
## )].(26b)
Again, by using the duality theory, the optimal solution for
β
v
is given by
β
v
## [u] =q
vu
## -th
largest(ε
v
[u,:]),∀u∈N(v),(27)
whose detailed proof can be found in Appendix B. With the
closed-form  solutions  given  in  (25)  and  (27),  the  value  of
the objective function in Problem (24) denoted as ̇z(q
v
## ,
## ˆ
## X
v
## )
can be obtained with low complexity. If ̇z(q
v
## ,
## ˆ
## X
v
)>0, the
predicted labelˆc
v
is robust.
## 5    ROBUSTNESSVERIFICATIONINWIRELESS
## COMMUNICATIONSYSTEMS
In  the  sections  above,  we  have  introduced  the  decentral-
ized  GNN  binary  classifier  and  formulated  a  robustness
verification problem to verify whether its predicted label is
robust. Note that the premise of employing the robustness
verification problem is that the local error bound vector,q
v
## ,
is  available,  which  can  be  estimated  from  received  SINRs
and depends on specific communication systems. Therefore,
in  this  section,  we  study  how  to  obtainq
v
and  justify  the
robustness  of  the  decentralized  GNN  binary  classifier  in
uncoded  and  coded  communication  systems,  respectively.
5.1    Robustness  Verification  in  Uncoded  Communica-
tion Systems
In uncoded communication systems, nodevis able to esti-
mate the BER,{
vu
,u∈N(v)}, of each received signal from
its corresponding SINR according to Section 3.2. Given that
the  BPSK  modulation  is  adopted,  the  BER  of  the  received
signalˆx
vu
is given by [45]
## 
vu
## =Q(
## √
## 2γ
vu
## ),(28)
whereQ(·)is    the    Q-function    defined    asQ(x)=
## ∫
## ∞
x
## 1
## √
## 2π
e
## −x
## 2
## /2
dx
## 6
.   By   i.i.d.   assumption   for   the   channel
impairment,q
vu
follows  the  Binomial  distribution,q
vu
## ∼
## B(p,
vu
). On the other hand, the error-tolerance of the de-
centralized GNN binary classifier is monotonic. Specifically,
if  it  is  robust  to  a  received  signal  with  more  errors  (large
q
vu
), it is also robust to a received signal with fewer errors
## (smallq
vu
).  Based  on  the  statistical  characteristics  ofq
vu
and  the  error-tolerance  monotonicity,  we  propose  a  new
metric, robustness probability, to measure the robustness of
the  decentralized  GNN  binary  classifier  in  uncoded  com-
munication systems.
As the name implies, the robustness probability of node
v, denoted asp
## (r)
v
, indicates the probability thatˆc
v
is robust
with the received signals
## ˆ
## X
v
## ={ˆx
vu
,∀u∈N(v)}. To give
the formula ofp
## (r)
v
, we further introduce a new variableq
## U
v
## ,
which is the solution of the following optimization problem
q
## U
v
## ,max
q
q,(29)
subject to
## ̇z(q
## ′
v
## ,
## ˆ
## X
v
## )>0,∀q
## ′
vu
≤q,u∈N(v),(29a)
where ̇z(·,·)is defined at the end of Section 4.3. Based on the
error-tolerance monotonicity, Problem (29) can be solved by
- Our  analysis  can  be  generalized  to  other  modulation  modes  by
changing (28) accordingly.

## 8
the bisection algorithm. From the definition ofq
## U
v
, ifq
vu
## ≤
q
## U
v
holds for all neighbors of nodev,ˆc
v
is robust. Therefore,
we definep
## (r)
v
asP(q
vu
## ≤q
## U
v
,∀u∈N(v)). Combined with
the fact thatq
vu
∼B(p,
vu
), the robustness probability of
nodevis given by
p
## (r)
v
## =
## ∏
u∈N(v)
## [
q
## U
v
## ∑
i=0
## (
p
i
## )
## (
vu
## )
i
## (1−
vu
## )
p−i
## ].(30)
In practice, a specific robustness requirement is generally
imposed on nodev. In other words, the robustness proba-
bility of nodevis supposed to be no smaller than a given
target robustness probability,p
## (t)
v
## . Ifp
## (r)
v
## ≥p
## (t)
v
, the robust-
ness  requirement  is  satisfied.  Otherwise,  retransmission  is
needed to enhance the prediction robustness, which will be
further discussed in Section 6.1.
5.2    Robustness Verification in Coded Communication
## Systems
As mentioned in Section 3.2, in coded communication sys-
tems, a transmitted signal can be correctly decoded by the
receiver  if  it  is  not  in  outage.  Therefore,ˆx
vu
## =x
u
and
q
vu
## = 0iflog(1+γ
vu
## )≥R
u
. Otherwise, the whole transmis-
sion packet corresponding tox
u
is discarded. In this case,
we  estimateˆx
vu
as  a  zero  vector  for  the  computation  of
## ˆc
v
## 7
and  the  corresponding  maximum  number  of  tolerable
errors isp, i.e.,q
vu
=p. Overall, the value ofq
vu
in coded
communication systems is given by
q
vu
## =
## {
p,iflog(1 +γ
vu
## )< R
u
## ,
## 0,otherwise.
## (31)
After  gettingq
v
based  on  (31),  we  solve  the  robustness
verification problem (12) and check whether ̇z(q
v
## ,
## ˆ
## X
v
## )>0.
If it is,ˆc
v
is robust and the robustness indicator of nodev
is set as 1, where the robustness indicator is a binary metric
to measure the robustness of the decentralized GNN binary
classifier in coded communication systems. Otherwise, the
robustness indicator of nodevis set as 0 and retransmission
is needed, which will be discussed in Section 6.2.
## 6    RETRANSMISSIONMECHANISM   FORROBUST-
## NESSENHANCEMENT
When  the  given  robustness  requirement  is  not  satisfied,
retransmission is needed to enhance the prediction robust-
ness. As mentioned in Section 3.2, the channel gain remains
static within a symbol block but is i.i.d over different blocks.
The channel diversity over different blocks can be exploited
by utilizing the maximal-ratio combining (MRC) technique.
Specifically,  ifx
u
is  transmitted  forTrounds  (one  initial
transmission  andT−1retransmissions)  from  nodeuto
nodev, allTreceived copies ofx
u
can be combined by the
MRC technique at nodevand a received signal denoted as
## ˆx
vu
(T)is obtained. The effective received SINR ofˆx
vu
## (T)
is
γ
vu
## (T) =
## T
## ∑
t=1
γ
vu
## (t),(32)
- If outages happen, the corresponding signal needs to be estimated,
even  with  random  guess,  to  facilitate  the  robustness  verification  pro-
cess.
whereγ
vu
(t)is the SINR of the signal received by nodev
from nodeufor thet-th transmission and is assumed known
at nodevaccording to Section 3.2. Obviously, retransmission
can contribute to decreasing the BER and the outage proba-
bility for both uncoded and coded communication systems.
This  further  enhances  the  robustness  of  the  decentralized
GNN binary classifier.
However, traditional retransmission mechanisms aim at
reliable transmission and will come to an end only when the
target BER is met and no neighbor is in outage for uncoded
and  coded  communication  systems,  respectively.  This  will
inevitably induce high communication overhead especially
for dense networks. To alleviate communication burden of
achieving  robust  predictions,  in  the  following,  we  adopt
the MRC technique to re-design retransmission mechanisms
with novel retransmission criteria and stopping rules for the
decentralized GNN binary classifier in uncoded and coded
communication systems, respectively.
6.1    Retransmission  in  Uncoded  Communication  Sys-
tems
In  this  part,  we  develop  the  retransmission  mechanism
when  the  predicted  label  of  nodevdoes  not  satisfy  the
robustness  requirement,  i.e.,p
## (r)
v
< p
## (t)
v
,  in  uncoded  com-
munication systems. First, we need to develop a criterion to
check whether a neighbor of nodevneeds to do retransmis-
sion. According to (28), nodevcan estimate the BER
vu
of
each received signal based on the received SINR. Generally,
when
vu
is large, the probability ofq
vu
## ≤q
## U
v
will be small,
which further leads to a small robustness probability of node
v.  Obviously,  we  need  to  find  out  those  received  signals
with large BER and ask the corresponding neighbors to do
retransmission.  To  achieve  this  goal,  we  first  introduce  a
new  variable,
## U
v
,  which  is  called  BER  bound  and  is  the
solution to the following equation
|N(v)|
## √
p
## (t)
v
## =
q
## U
v
## ∑
i=0
## (
p
i
## )
## (
## U
v
## )
i
## (1−
## U
v
## )
p−i
## .(33)
Based on the above definition,
## U
v
can be interpreted as the
maximum  BER  of  each  received  signal  to  guarantee  that
the  robustness  probability  ofˆc
v
is  no  smaller  thanp
## (t)
v
## .  In
this  way,  we  can  use
## U
v
as  a  threshold  to  check  whether
retransmission  is  needed.  Specifically,  if
vu
## > 
## U
v
,  nodeu
needs to retransmitx
u
to nodev.
With  the  above  retransmission  criterion  and  the  MRC
technique,  the  retransmission  mechanism  for  the  decen-
tralized  GNN  binary  classifier  in  uncoded  communication
systems  is  summarized  as  Algorithm  1  and  described  as
follows.  After  the  initial  transmission  and  prediction,  if
p
## (r)
v
< p
## (t)
v
, nodevrequests each neighboruwith
vu
## > 
## U
v
to  retransmit  their  node  features.  By  using  the  MRC  tech-
nique, nodevcoherently combines the received copies for
each  retransmitted  signal,  computes  their  corresponding
effective  SINR  as  (32),  and  updates  the  received  sliced
feature  matrix
## ˆ
## X
v
.  Then,  nodevre-predicts  its  labelˆc
v
and re-computes the robustness probabilityp
## (r)
v
. The whole
transmission  process  ends  whenp
## (r)
v
finally  becomes  no
smaller thanp
## (t)
v
## .

## 9
Algorithm  1Decentralized  GNN  Binary  Classifier  in  Un-
coded Communication Systems
1:fornodevinVdo
2:Initial transmission:
3:Send transmission request to each neighbor inN(v).
4:Receive signals from neighbors:{
## ˆ
x
vu
,u∈N(v)}(or say
## ˆ
## X
v
## ).
5:Compute   BERs   for   all   received   signals   using   (28):
## {
vu
,u∈N(v)}.
6:Use local GNN copy and get the predicted labelˆc
v
## .
7:Computep
## (r)
v
using (30).
8:Retransmission:
## 9:whilep
## (r)
v
< p
## (t)
v
do
10:Getq
## U
v
by solving Problem (29).
11:Get retransmission threshold
## U
v
using (33).
12:Send  retransmission  request  to  each  neighboruwith
## 
vu
## > 
## U
v
## .
## 13:forneighboruwith
vu
## > 
## U
v
do
14:Retransmitx
u
to nodev.
15:end for
16:Use the MRC technique to combine all received copies
for each neighbor with
vu
## > 
## U
v
## .
17:Re-compute BERs and update
## ˆ
## X
v
## .
18:Re-computeˆc
v
andp
## (r)
v
## .
19:end while
20:end for
6.2    Retransmission in Coded Communication Systems
In  this  part,  we  develop  the  retransmission  mechanism
when  the  predicted  label  of  nodevis  not  robust,  i.e.,
## ̇z(q
v
## ,
## ˆ
## X
v
)<0,  in  coded  communication  systems.  Obvi-
ously, not all received signals but only those in outage need
to be retransmitted. In other words, iflog(1 +γ
vu
## )< R
u
## ,
nodeuneeds to retransmitx
u
to nodev. By using the MRC
technique, all received copies ofx
u
are coherently combined
and  the  effective  SINR  is  given  by  (32),  which  is  used  to
check  whether  the  effective  received  signal  is  in  outage.
Specifically, afterTtransmissions, iflog(1 +γ
vu
## (T))≥R
u
## ,
it indicates thatˆx
vu
(T) =x
v
andq
vu
(T) = 0. Otherwise,
## ˆx
vu
(T)  =0andq
vu
(T)  =p.  In  this  way,
## ˆ
## X
v
andq
v
are  updated,  which  enables  nodevto  re-predict  its  label
and  re-solve  Problem  (12)  to  check  the  robustness  of  the
newly-obtained  predicted  label.  If  it  is  robust,  the  whole
transmission  process  ends.  The  retransmission  mechanism
for the decentralized GNN binary classifier in coded com-
munication systems is summarized as Algorithm 2.
## 7    SIMULATIONRESULTS
In this section, we use simulation results to show the perfor-
mance of the decentralized GNN binary classifier in wireless
communication systems and validate the effectiveness of the
proposed retransmission mechanisms. We also pay attention
to  the  impact  of  some  key  parameters  about  the  network
design  and  retransmission  mechanisms  to  shed  lights  on
practical implementation.
## 7.1    Simulation Setup
We  conduct  the  simulation  on  the  synthetic  random  geo-
metric graph data. To be more specific, we consider a 2,000
m by 2,000 m two-dimensional square area withNnodes,
which are uniformly distributed in the area. Moreover, we
set the communication radius as 500 m, which indicates that
Algorithm 2Decentralized GNN Binary Classifier in Coded
## Communication Systems
1:fornodevinVdo
2:Initial transmission:
3:Send transmission request to each neighbor inN(v).
4:Receive signals from neighbors:{
## ˆ
x
vu
,u∈N(v)}(or say
## ˆ
## X
v
## ).
5:Check whether an outage occurs for each received signal
and getq
v
using (31).
6:Use local GNN copy and get the predicted labelˆc
v
## .
7:Solve Problem (12) and get ̇z(q
v
## ,
## ˆ
## X
v
## ).
8:Retransmission:
## 9:while ̇z(q
v
## ,
## ˆ
## X
v
## )<0do
10:Send  retransmission  request  to  each  neighboruin
outage.
11:forneighboruin outagedo
12:Retransmitx
u
to nodev.
13:end for
14:Use the MRC technique to combine all received copies
for each neighbor in outage.
15:Re-check  whether  an  outage  occurs  for  each  newly
received signal.
16:Update
## ˆ
## X
v
andq
v
## .
17:Re-computeˆc
v
and ̇z(q
v
## ,
## ˆ
## X
v
## ).
18:end while
19:end for
two nodes are connected if their distance is smaller than 500
m. Furthermore, each graph corresponds to a binary classi-
fication problem in a wireless communication system and a
specific GNN binary classifierJ(·;W)is generated to solve
it.  Following  [46],  each  entry  of  the  parameters  in  setW
is independently generated from the Gaussian distribution
## N(0,10
## 2
). In a similar way, for all nodes in the graph, each
entry  of  their  node  features{x
v
## }
v∈N(v)
is  independently
generated  by  following  the  Bernoulli  distribution  whose
successful probability is 0.3. After that, the true labels of all
nodes{c
v
## }
v∈N(v)
are  obtained  by  using  the  GNN  binary
classifier  in  (6),  which  suggests  that  the  misclassification
rate  will  be  0  if  the  wireless  transmission  is  perfect.  For
simplicity,  we  assume  that  all  nodes  have  the  same  target
robustness  probability,  and  transmit  at  the  same  data  rate
and power, i.e.,p
## (t)
v
## =p
## (t)
## ,R
v
## =R,P
v
=P,∀v∈ V. And
we  do  not  consider  interference  among  neighbors  in  the
following  simulation.  Unless  otherwise  stated,  the  values
of  these  three  parameters  are  preset  as  80%,  1  bit/s/Hz,
and 0.1 w, respectively. Throughout this section, presented
results  are  the  average  performance  over  all  nodes  in  200
testing graphs. Our simulation parameters are summarized
in Table 1.
## TABLE 1
## Simulation Parameters
ParameterValue
Square Area2,000 m×2,000 m
Communication Radius500 m
Bandwidth10 MHz
Noise Spectral Density-174 dBm/Hz
## Path Loss Model128.1+37.6log(d[km])
Shadowing Standard Deviation,std8 dB
## Target Robustness Probability,p
## (t)
## 80%
Transmit Data Rate,R
1 bit/s/Hz
Transmit Power,P
0.1 w
## Node Feature Dimension,p
## 32
Hidden State Dimension,D
## 32
## Graph Filter,
## ˆ
## A
Unnormalized graph filter,
## ˆ
## A=A+I
## N
## [40]

## 10
## TABLE 2
#Transmission Ratio between the Traditional and the Proposed
Retransmission Mechanism for Scenarios withN= 200
## Communication
## Mode
## Ratio
## T
## Transmit Power
## (w)
## 0.10.51.01.52.0
## Uncoded1.521.471.421.421.42
## Coded2.022.001.941.991.59
7.2    Simulation  Results  in  Uncoded  Communication
## Systems
7.2.1  The Performance without Retransmission
First, we test the performance of the decentralized GNN bi-
nary classifier in uncoded communication systems without
retransmission. Specifically, we pay attention to the misclas-
sification  rate  and  the  percentage  of  robust  nodes  without
retransmission. The results are summarized in Figs. 3(a) and
3(b), where “w/o” is the abbreviation for “without”. From
the  figures,  it  can  be  seen  that  when  the  transmit  power
is  small,  the  imperfect  transmission  would  lead  to  about
11%-13%  incorrect  predictions.  With  the  increase  of  the
transmit power, the received SINR increases, which further
decreases  the  BER  of  the  received  signal.  Therefore,  the
misclassification rate decreases and the percentage of robust
nodes increases. Moreover, both metrics change at a decreas-
ing  speed  when  the  transmit  power  increases,  indicating
that increasing power only leads to a limited performance
enhancement  for  the  decentralized  GNN  binary  classifier.
Without  other  mechanisms,  it  takes  extremely  high  power
consumption to achieve the robustness requirement, which
suggests  the  necessity  of  the  retransmission  mechanism
especially for power-limited systems.
7.2.2  The Performance with Retransmission
To show the performance of the decentralized GNN in un-
coded communication systems with retransmission, we fo-
cus on the misclassification rate with retransmission and the
number of average needed transmission rounds to achieve
the  robustness  requirement.  The  results  are  summarized
in  Figs.  3(a)  and  3(c),  where  “w/”  is  the  abbreviation  for
“with”. From Fig. 3(a), after each node achieving the preset
robustness  requirementp
## (t)
=  80%,  the  misclassification
rate  is  around  0,  which  suggests  that  the  retransmission
mechanism proposed in Section 6.1 can efficiently decrease
incorrect predictions and enhance the prediction robustness.
Furthermore, Fig. 3(c) suggests that the number of average
needed  transmission  rounds  to  achieve  the  robustness  re-
quirement  decreases  with  the  transmit  power.  The  reason
has been discussed in Section 7.2.1. Larger transmit powers
bring about fewer errors, and therefore fewer transmission
rounds are needed to achieve the presetp
## (t)
## . Undoubtedly,
both metrics are closely related to the value ofp
## (t)
, which
will be further discussed later.
To  further  validate  the  advantage  of  the  proposed  re-
transmission mechanism, we compare it with the traditional
retransmission  mechanism  where  the  retransmission  will
stop until the BER of the received signals from all neighbors
are  smaller  than  a  given  threshold,  which  is  manually  set
in advance. To achieve a fair comparison, the BER threshold
of  the  traditional  retransmission  mechanism  should  be  set
## 0.10.30.50.70.91.11.31.51.71.9
## Transmit Power(w)
## 0.00
## 0.02
## 0.04
## 0.06
## 0.08
## 0.10
## 0.12
## Misclassification Rate
N=50, w/o Retransmission
N=100, w/o Retransmission
N=150, w/o Retransmission
N=200, w/o Retransmission
N=50, w/ Retransmission
N=100, w/ Retransmission
N=150, w/ Retransmission
N=200, w/ Retransmission
(a)Misclassification rate w/o and w/ retransmission.
## 0.10.30.50.70.91.11.31.51.71.9
## Transmit Power(w)
## 0.0
## 0.1
## 0.2
## 0.3
## 0.4
## 0.5
## 0.6
## 0.7
Percentage of Robust Nodes
## N=50
## N=100
## N=150
## N=200
(b)Percentage of robust nodes w/o retransmission.
## 0.10.30.50.70.91.11.31.51.71.9
## Transmit Power(w)
## 1.5
## 2.0
## 2.5
## 3.0
## 3.5
#Transmission
## N=50
## N=100
## N=150
## N=200
(c)Average needed transmission rounds.
Fig. 3. Simulation results for the decentralized GNN binary classifier in
uncoded communication systems.
to be comparable with the proposed retransmission mech-
anism,  i.e.,
## U
v
.  However  the  value  of
## U
v
changes  for  each
transmission. We notice that its value varies from3×10
## −4
to9×10
## −5
during  the  above  simulation.  Therefore,  to  be
conservative  about  our  performance  gain,  we  set  the  BER
threshold  of  the  traditional  retransmission  mechanism  as
## 3×10
## −4
in  the  following  simulation.  Specifically,  we  pay
attention  to  the  gain  in  terms  of  the  number  of  average
needed transmission rounds, #Transmission, and the results
are  summarized  in  Table  2,  whereRatio
## T
refers  to  the
ratio between the #Transmission of the traditional and the
proposed  retransmission  mechanisms.  The  results  suggest
that our proposed retransmission mechanism is superior to
the  traditional  retransmission  mechanism  especially  when
the transmit power is small.
7.2.3  The Impact of Target Robustness Probability
In   uncoded   communication   systems,   the   performance
highly depends on the value of the target robustness proba-

## 11
bility as mentioned above. Therefore, in this part, we study
the  impact  ofp
## (t)
with  fixed  transmit  powerP=  0.1
w  and  the  simulation  results  are  summarized  in  Fig.  4.
Obviously, with the increase ofp
## (t)
, the misclassification rate
with retransmission decreases and finally converges to 0 (for
p
## (t)
≥80%) as suggested in Fig. 4(a). Also, fewer nodes can
achieve the robustness requirement without retransmission
as indicated by Fig. 4(b) and eventually more transmission
rounds  are  needed  as  shown  in  Fig.  4(c).  Furthermore,
it  is  observed  that  all  three  metrics  change  very  sharply
when  increasingp
## (t)
from  0  to10%,  which  indicates  that
a low robustness requirement already helps a lot to enhance
the  prediction  accuracy.  Another  important  observation  is
that  the  number  of  average  needed  transmission  rounds
increases  very  quickly  whenp
## (t)
≥90%.  Given  that  the
misclassification rate converges to 0 whenp
## (t)
reaches 80%,
there  is  no  need  to  setp
## (t)
larger  than  80%  for  robust
predictions, which does not enhance the prediction accuracy
but  leads  to  extra  communication  overhead.  Obviously,
the  threshold  value  (80%  in  this  test  setting)  varies  with
different  applications,  but  the  key  insight  concerning  the
trade-off  between  prediction  accuracy  and  communication
overhead  when  selecting  the  value  ofp
## (t)
always  holds.
Indeed,  it  should  be  reasonably  chosen  according  to  the
specific accuracy requirement in practice.
7.3    Simulation Results in Coded Communication Sys-
tems
7.3.1  The Performance without Retransmission
Similar to Section 7.2.1, we use the misclassification rate and
the  percentage  of  robust  nodes  without  retransmission  as
two  metrics  to  show  the  performance  of  the  decentralized
GNN  binary  classifier  in  coded  communication  systems
without retransmission. The results are summarized in Figs.
5(a) and 5(b). From the figures, it can be seen that the impact
of the transmit power is similar to that in uncoded systems.
However, by comparing the simulation results in Figs. 3 and
5, with the same transmit power, the decentralized GNN in
coded  communication  systems  has  a  smaller  misclassifica-
tion  rate  and  a  larger  percentage  of  robust  nodes,  which
indicates the benefits of coding before transmission.
7.3.2  The Performance with Retransmission
In  this  part,  we  study  the  performance  of  the  decentral-
ized GNN binary classifier in coded systems with retrans-
mission.  Different  from  uncoded  communication  systems
where retransmission can only guarantee that the predicted
label  is  robust  with  a  probabilityp
## (t)
,  the  predicted  label
in  coded  communication  systems  with  retransmission  is
definitely  robust,  i.e.,  equals  the  true  label.  This  indicates
that the misclassification rate with retransmission is always
0  in  coded  communication  systems.  Therefore,  we  only
use the number of average needed transmission rounds to
achieve  robustness  as  a  metric  in  this  part  and  the  results
are  summarized  in  Fig.  5(c).  Meanwhile,  the  comparison
with  the  traditional  retransmission  mechanism  where  the
retransmission  will  stop  until  no  neighbor  is  in  outage  is
presented in Table 2.
Similar  to  the  analysis  in  Section  7.2.2,  the  number  of
average  needed  transmission  rounds  decreases  with  the
## 0.00.20.40.60.81.0
p
## (t)
## 0.00
## 0.02
## 0.04
## 0.06
## 0.08
## 0.10
## 0.12
## Misclassification Rate
## N=50
## N=100
## N=150
## N=200
(a)Misclassification rate w/ retransmission.
## 0.00.20.40.60.81.0
p
## (t)
## 0.0
## 0.2
## 0.4
## 0.6
## 0.8
## 1.0
Percentage of Robust Nodes
## N=50
## N=100
## N=150
## N=200
(b)Percentage of robust nodes w/o retransmission.
## 0.00.20.40.60.81.0
p
## (t)
## 1.0
## 1.5
## 2.0
## 2.5
## 3.0
## 3.5
## 4.0
#Transmission
## N=50
## N=100
## N=150
## N=200
(c)Average needed transmission rounds.
Fig. 4. Simulation results in uncoded communication systems with dif-
ferent target robustness probability.
transmit  power  and  is  only  50%  of  that  with  the  tradi-
tional retransmission mechanism. Moreover, with the same
transmit power, coded communication systems need fewer
transmission  rounds  to  achieve  robustness  requirements
than uncoded communication systems. This again validates
the  superiority  of  coded  systems  in  terms  of  prediction
robustness.
7.3.3  The Impact of Transmit Data Rate
Transmit  data  rate  is  an  important  parameter  in  coded
communication systems, which directly influences the out-
age  probability  and  the  time  consumption.  Therefore,  we
study  the  impact  of  transmit  data  rate  on  the  robustness
of  coded  systems.  The  results  are  summarized  in  Fig.  6,
where the effective data rate per transmission round in Fig.
6(d)  is  defined  as  the  ratio  between  the  transmit  data  rate
and the number of needed transmission rounds to achieve
robustness.  Obviously,  it  is  negatively  related  to  the  time

## 12
## 0.10.30.50.70.91.11.31.51.71.9
## Transmit Power(w)
## 0.02
## 0.04
## 0.06
## 0.08
## 0.10
## 0.12
## Misclassification Rate
## N=50
## N=100
## N=150
## N=200
(a)Misclassification rate w/o retransmission.
## 0.10.30.50.70.91.11.31.51.71.9
## Transmit Power(w)
## 0.2
## 0.4
## 0.6
## 0.8
Percentage of Robust Nodes
## N=50
## N=100
## N=150
## N=200
(b)Percentage of robust nodes w/o retransmission.
## 0.10.30.50.70.91.11.31.51.71.9
## Transmit Power(w)
## 1.2
## 1.4
## 1.6
## 1.8
## 2.0
## 2.2
## 2.4
#Transmission
## N=50
## N=100
## N=150
## N=200
(c)Average needed transmission rounds.
Fig.  5.  Simulation  results  for  decentralized  GNN  binary  classifier  in
coded communication systems.
consumption of the decentralized GNN binary classifier to
achieve robustness (Algorithm 2).
From Figs. 6(a) and 6(b), larger transmit data rate would
deteriorate  the  prediction  robustness  (larger  misclassifica-
tion rates and smaller percentages of robust nodes without
retransmission).  With  the  same  preset  transmit  power  (0.1
w),  larger  transmit  data  rate  would  lead  to  higher  outage
probability of received signals. Accordingly, more transmis-
sion  rounds  are  needed  to  achieve  robustness  with  larger
transmit  data  rate  as  shown  in  Fig.  6(c).  Furthermore,  the
effective  transmit  data  rate  per  transmission  round  first
increases and then decreases with the transmit data rate as
can  be  seen  in  Fig.  6(d).  From  this  figure,  a  suitable  value
ofR(that maximizes the effective data rate) should be 3.5
bit/s/Hz  for  this  test  setting,  which  is  variant  in  different
applications.  The  results  indicate  that  the  selection  of  the
transmit  data  rate  also  involves  various  trade-offs  (similar
to the conclusion in Section 7.2.3 aboutp
## (t)
), which should
be reasonably chosen for practical implementation.
## 0246810
R(bit/s/Hz)
## 0.05
## 0.10
## 0.15
## 0.20
## 0.25
## 0.30
## 0.35
## 0.40
## Misclassification Rate
## N=50
## N=100
## N=150
## N=200
(a)Misclassification rate w/o retransmission.
## 0246810
R(bit/s/Hz)
## 0.0
## 0.1
## 0.2
## 0.3
## 0.4
## 0.5
## 0.6
## 0.7
Percentage of Robust Nodes
## N=50
## N=100
## N=150
## N=200
(b)Percentage of robust nodes w/o retransmission.
## 0246810
R(bit/s/Hz)
## 0
## 10
## 20
## 30
## 40
## 50
## 60
#Transmission
## N=50
## N=100
## N=150
## N=200
(c)Average needed transmission rounds.
## 0246810
R(bit/s/Hz)
## 0.2
## 0.4
## 0.6
## 0.8
## 1.0
## Effective Dara Rate
## N=50
## N=100
## N=150
## N=200
(d)Effective data rate per transmission round.
Fig. 6. Simulation results in coded communication systems with different
transmit data rates.

## 13
## TABLE 3
Average Node Degree for Graphs with Different Node Densities
Number of Nodes,N50100150200
## Average Node Degree7.6115.5623.3331.15
7.4    The Impact of Network Parameters
To  get  more  insights  about  the  wireless  network  design
and practical implementation, we study the impact of two
important  network  parameters,  i.e.,  the  node  density  and
the node feature dimension, in this section.
7.4.1  The Impact of Node Density
First,  we  study  the  impact  of  the  node  density  on  the
decentralized  GNN  binary  classifier  in  wireless  commu-
nication  systems.  To  this  end,  we  conduct  simulation  on
graphs  with  different  numbers  of  nodes  located  in  a  fixed
area  size  (2,000m×2,000m).  The  results  are  summarized
in  Figs.  3,  4,  5,  and  6.  From  these  figures,  increasing  the
node  density  would  deteriorate  the  performance  of  the
decentralized  GNN  binary  classifier.  Specifically,  in  both
uncoded  and  coded  communication  systems,  larger  node
densities  lead  to  larger  misclassification  rates  and  smaller
percentages of robust nodes without retransmission. When
retransmission  mechanism  is  used,  the  predicted  results
must satisfy the target robustness probability. Therefore, the
misclassification rate with retransmission are always around
0  regardless  of  the  node  density  and  the  corresponding
curves  are  close  to  each  other.  However  the  correspond-
ing communication overhead is different. Specifically, more
transmission  rounds  are  needed  for  networks  with  larger
node  densities  to  achieve  a  given  robustness  requirement.
This can be explained as follows. The node density directly
influences  the  number  of  neighbors  of  each  node  in  the
graph, i.e., node degree|N(v)|. As shown in Table 3, larger
node  densities  correspond  to  larger  node  degrees.  For  un-
coded  communication  systems,  larger  node  degrees  lead
to  smaller  robustness  probability  for  given  SINR  or  BER
of  the  received  signal  based  on  (30).  On  the  other  hand,
for  coded  communication  systems,  larger  node  degrees
may  increase  the  number  of  neighbors  in  outage,  which
deteriorates  the  prediction  robustness.  Overall,  networks
with small node densities are preferred in terms of predic-
tion robustness. Nowadays, however, ultra-dense networks
(UDNs) are prevalent, where neighborhood sampling tech-
nique can be utilized to enhance the prediction robustness
of the decentralized GNN.
7.4.2  The Impact of Node Feature Dimension
Besides the node density mentioned above, the node feature
dimension is also a key parameter for the practical network
design,  which  directly  corresponds  to  the  length  of  the
packet  to  be  transmitted.  In  the  following,  we  study  the
impact of the node feature dimension on the decentralized
GNN  binary  classifier  in  wireless  communication  systems
withN=  50.  The  simulation  results  are  summarized  in
Figs. 7 and 8.
As can be seen, the impact of the node feature dimension
for uncoded and coded communication systems are differ-
ent. From Fig. 7, larger node feature dimensions deteriorate
the  robustness  of  the  decentralized  GNN  binary  classifier
in uncoded communication systems (larger misclassification
## 0.10.30.50.70.91.11.31.51.71.9
## Transmit Power(w)
## 0.00
## 0.02
## 0.04
## 0.06
## 0.08
## 0.10
## Misclassification Rate
p=8, w/o Retransmission
p=16, w/o Retransmission
p=32, w/o Retransmission
p=64, w/o Retransmission
p=128, w/o Retransmission
p=8, w/ Retransmission
p=16, w/ Retransmission
p=32, w/ Retransmission
p=64, w/ Retransmission
p=128, w/ Retransmission
(a)Misclassification rate w/o and w/ retransmission.
## 0.10.30.50.70.91.11.31.51.71.9
## Transmit Power(w)
## 0.1
## 0.2
## 0.3
## 0.4
## 0.5
## 0.6
## 0.7
## 0.8
Percentage of Robust Nodes
p=8
p=16
p=32
p=64
p=128
(b)Percentage of robust nodes w/o retransmission.
## 0.10.30.50.70.91.11.31.51.71.9
## Transmit Power(w)
## 1.2
## 1.4
## 1.6
## 1.8
## 2.0
## 2.2
## 2.4
## 2.6
#Transmission
p=8
p=16
p=32
p=64
p=128
(c)Average needed transmission rounds.
Fig. 7. Simulation results in uncoded communication systems with dif-
ferent node feature dimensions.
rates  and  smaller  percentages  of  robust  nodes  without  re-
transmission).  Again,  this  can  be  explained  based  on  the
definition of robustness probability in (30). From (30), when
SINR  or  BER  of  the  received  signal  is  fixed,  increasingp
leads  to  smaller  robustness  probability.  Accordingly,  more
transmission  rounds  are  needed  for  networks  with  larger
node  feature  dimensions  to  achieve  a  given  robustness
requirement, as depicted in Fig. 7(c).
However,  the  robustness  of  the  decentralized  GNN  bi-
nary  classifier  in  coded  communication  systems  does  not
change  withp.  The  reason  is  that  packet-level  errors  are
considered in coded communication systems and the length
of each packet does not matter (so long as its transmission
can  be  completed  within  the  coherence  time).  Based  on
the  above  simulation  results,  for  uncoded  communication
systems, we need to constraint the node feature dimension.
As  mentioned  in  Section  3.1,  the  node  feature  dimension
is  related  to  the  quantization  precision.  Higher-precision

## 14
## 0.10.30.50.70.91.11.31.51.71.9
## Transmit Power(w)
## 0.02
## 0.04
## 0.06
## 0.08
## 0.10
## Misclassification Rate
p=8
p=16
p=32
p=64
p=128
(a)Misclassification rate w/o retransmission.
## 0.10.30.50.70.91.11.31.51.71.9
## Transmit Power(w)
## 0.4
## 0.5
## 0.6
## 0.7
## 0.8
## 0.9
Percentage of Robust Nodes
p=8
p=16
p=32
p=64
p=128
(b)Percentage of robust nodes w/o retransmission.
## 0.10.30.50.70.91.11.31.51.71.9
## Transmit Power(w)
## 1.1
## 1.2
## 1.3
## 1.4
## 1.5
## 1.6
## 1.7
## 1.8
#Transmission
p=8
p=16
p=32
p=64
p=128
(c)Average needed transmission rounds.
Fig. 8. Simulation results in coded communication systems with different
node feature dimensions.
quantization  on  the  internal  characteristics  leads  to  larger
node feature dimension but alleviates the difficulty of learn-
ing a good GNN model. Therefore, there exists a trade-off
between the training difficulty and the prediction robustness
for  the  decentralized  GNN  binary  classifier  in  uncoded
communication systems.
7.5    Comparison between Uncoded and Coded Commu-
nication Systems
Up  to  this  point,  we  have  analyzed  and  tested  the  per-
formance  of  the  decentralized  GNN  binary  classifier  and
the  corresponding  retransmission  mechanisms  in  both  un-
coded  and  coded  communication  systems.  As  a  summary
of  the  discussion  in  this  section,  we  highlight  some  major
differences between the two communication systems in Ta-
ble 4. Overall speaking, coded communication systems are
superior to uncoded communication systems for the robust
implementation of the GNN binary classifier. Undoubtedly,
## TABLE 4
Comparison between Uncoded and Coded Communication Systems
System ModelUnodedCoded
ErrorBit-level (BER)Packet-level (Outage)
Robustness MetricRobustness ProbabilityRobustness Indicator
## Misclassification Rate
LargerSmaller
Percentage of
## Robust Nodes
LargerSmaller
## Average Needed
## Retransmission Rounds
MoreFewer
Scalability on Node
## Feature Dimension
LimitedStrong
transmission with coded signals induces overhead in other
aspects, such as the decoding delay. Choosing specific trans-
mission mode is important for specific wireless applications.
## 8    CONCLUSION
GNN  is  a  potentially  powerful  tool  for  a  wide  range  of
applications  in  wireless  communication  systems.  Differ-
ent  from  other  widely  used  neural  network  models,  the
inference  stage  of  the  GNN  can  be  naturally  used  in  a
decentralized  manner  with  information  exchanges  among
neighbors over wireless channels. However, wireless trans-
mission is generally imperfect due to the noise and fading
impairments, which is the main bottleneck of the decentral-
ized  GNN.  Therefore,  by  using  the  GNN  binary  classifier
as  an  example,  this  paper  analyzes  the  performance  the
decentralized  GNN  during  the  inference  stage  in  wire-
less  communication  systems  and  develops  retransmission
mechanisms to enhance the prediction robustness. We first
develop  a  methodology  to  check  whether  the  predicted
labels are robust. Then we analyze the performance of the
decentralized  GNN  binary  classifier  in  both  uncoded  and
coded  communication  systems.  Furthermore,  we  develop
novel retransmission mechanisms to enhance the prediction
robustness  in  the  above  two  communication  systems.  To
verify  our  analysis  and  the  effectiveness  of  the  proposed
retransmission  mechanisms,  we  conduct  simulations  on
synthetic  graph  data.  The  results  suggest  that  our  pro-
posed  retransmission  mechanisms  efficiently  enhance  the
robustness of the decentralized GNN. We also provide some
insights  into  related  wireless  networks  design  and  practi-
cal implementation. The proposed analysis, retransmission
mechanisms,  and  corresponding  insights  are  applicable  to
any GNN based decentralized binary control/management
in wireless communication systems.
As  far  as  we  know,  we  are  among  the  first  to  study
the  robust  decentralized  inference  with  GNNs  over  noisy
wireless channels. The current work represents a first step
towards this goal and some open problems still need further
investigation.  First,  this  paper  focuses  on  a  single-layer
GNN binary classifier, where nodes only need to exchange
node features with each other. For multi-layer GNNs, how-
ever, hidden states at different layers also need to be shared
among  neighbors  through  wireless  channels,  for  which
the synchronization among neighbors cannot be neglected.
Therefore,  designing  effective  synchronization  protocol  is
an important future direction to extend the analysis in this
paper.  Furthermore,  we  assume  the  existence  of  a  well-
trained GNN model and the accuracy of the decentralized

## 15
GNN with perfect transmission is 100% to simplify the anal-
ysis.  However,  this  assumption  may  not  hold  in  practice.
Besides  imperfect  transmission,  incorrect  predictions  may
be caused by the limited generalizability of the GNN model
on unseen samples as well. How to analyze the robustness
of  the  decentralized  GNN  with  limited  generalizability  to
testing  samples  is  worth  future  investigation.  Moreover,
all  unqualified  neighbors  are  asked  to  re-transmit  in  our
proposed retransmission mechanism and the robustness is
re-checked after all retransmission is done. In practice, the
retransmission is generally done in serial. It is possible that
after  retransmission  from  some  (but  not  all)  unqualified
neighbors, the robustness can be achieved and the order of
retransmission  may  matter.  Investigating  reasonable  order
of retransmission to reduce the communication overhead is
an interesting topic. Finally, we only consider uncoded and
simplified coded communication systems in this paper for
theoretical analysis. However, error correction codes, cyclic
redundancy check or other more complicated coding mech-
anisms which can help detect and correct errors are usually
adopted in practical systems. These mechanisms definitely
influence  the  robustness  of  the  decentralized  GNN.  One
can also consider other techniques, such as the joint source-
channel coding and the error correction mechanism, instead
of  the  retransmission  mechanism  to  further  enhance  the
robustness  of  the  decentralized  GNN  in  wireless  commu-
nication systems.
## REFERENCES
[1]  W. Saad, M. Bennis, and M. Chen, “A vision of 6G wireless systems:
Applications,  trends,  technologies,  and  open  research  problems,”
IEEE Netw., vol. 34, no. 3, pp. 134–142, May/Jun. 2020.
[2]  T. O’Shea and J. Hoydis, “An introduction to deep learning for the
physical layer,”IEEE Trans. Cogn. Commun. Netw., vol. 3, no. 4, pp.
## 563–575, Dec. 2017.
[3]  F.  Lianget.al.,  “An  iterative  BP-CNN  architecture  for  channel  de-
coding,”IEEE J. Sel. Topics Signal Process., vol. 12, no. 1, pp. 144–159,
## Feb. 2018.
[4]  Z.  Qinet.al.,  “Deep  learning  in  physical  layer  communications,”
IEEE Wireless Commun., vol. 26, no. 2, pp. 93–99, Apr. 2019.
[5]  Q.  Huet.al.,  “Iterative  algorithm  induced  deep-unfolding  neural
networks:  Precoding  design  for  multiuser  MIMO  systems,”IEEE
Trans. Wireless Commun., vol. 20, no. 2, pp. 1394–1410, Feb. 2021.
[6]  H. Sunet.al., “Learning to optimize: Training deep neural networks
for interference management,”IEEE Trans. Signal Process., vol. 66,
no. 20, pp. 5438–5453, Oct. 2018.
[7]  Y. Shenet.al., “LORM: Learning to optimize for resource manage-
ment in wireless networks with few training samples,”IEEE Trans.
Wireless Commun., vol. 19, no. 1, pp. 665–679, Jan. 2020.
[8]  M.  Lee,  G.  Yu,  and  G.  Y.  Li,  “Learning  to  branch:  Accelerating
resource allocation in wireless networks,”IEEE Trans. Veh. Technol.,
vol. 69, no. 1, pp. 958–970, Jan. 2020.
[9]  W. Cuiet.al., “Spatial deep learning for wireless scheduling,”IEEE
J. Sel. Areas Commun., vol. 37, no. 6, pp. 1248–1261, Jun. 2019.
[10]  M.  Leeet.al.,  “Graph  embedding  based  wireless  link  scheduling
with few training samples,”IEEE Trans. Wireless Commun., vol. 20,
no. 4, pp. 2282–2294, Apr. 2021.
[11]  H. Ye, G. Y. Li, and B.-H. F. Juang, “Deep reinforcement learning
based  resource  allocation  for  V2V  communications,”IEEE Trans.
Veh. Technol.,vol. 68, no. 4, pp. 3163–3173, Apr. 2019.
[12]  M. Wang, Y. Cui, X. Wang, S. Xiao, and J. Jiang, “Machine learning
for  networking:  WorkFlow,  advances  and  opportunities,”IEEE
Netw., vol. 32, no. 2, pp. 92–99, Mar./Apr. 2018.
[13]  E. Zeydanet al., “Big data caching for networking: Moving from
cloud to edge,”IEEE Commun. Mag., vol. 54, no. 9, pp. 36–42, Sep.
## 2016.
[14]  Z. Wuet.al., “A comprehensive survey on graph neural networks,”
arXiv preprint arXiv:1901.00596, Dec. 2019.
[15]  J. Zhouet.al., “Graph neural networks: A review of methods and
applications,”arXiv preprint arXiv:1812.08434, Jul. 2019.
[16]  D.  Xuet.al.,  “Scene  graph  generation  by  iterative  message  pass-
ing,” inProc. of CVPR, vol. 2, 2017.
[17]  H. Yaoet.al., “Deep multi-view spatial-temporal network for taxi
demand prediction,” inProc. of AAAI, 2018, pp. 2588–2595.
[18]  A. Foutet.al., “Protein interface prediction using graph convolu-
tional networks,” inProc. of NIPS, 2017, pp. 6530–6539.
[19]  W. Jinet.al., “Adversarial attacks and defenses on graphs: A review
and empirical study,”arXiv preprint arXiv:2003.00653, 2020.
[20]  H.  Daiet.al.,  “Adversarial  attack  on  graph  structured  data,”  in
Proc. of ICML, Jul. 2018, pp. 1115-1124.
[21]  K.  Xuet.al.,  “Topology  attack  and  defense  for  graph  neural  net-
works:  An  optimization  perspective,”  inProc. of IJCAI,  2019,  pp.
## 3961–3967.
[22]  V. N. Ioannidiset.al., “Graphsac: Detecting anomalies in large-scale
graphs,”arXiv preprint arXiv:1910.09589, 2019.
[23]  Y. Zhanget.al., “Comparing and detecting adversarial attacks for
graph deep learning,” inProc. Int. Conf. Learning Representation, May
## 2019.
[24]  D. Zhu,et.al., “Robust graph convolutional networks against ad-
versarial attacks,” inProc. of KDD, Aug. 2019, pp. 1399–1407.
[25]  M.  Jinet.al.,  “Power  up!  robust  graph  convolutional  network
against  evasion  attacks  based  on  graph  powering,”arXiv preprint
arXiv:1905.10029, 2019.
## [26]  D. Z
## ̈
ugner and S. G
## ̈
unnemann, “Certifiable robustness and robust
training for graph convolutional networks,” inProc. of KDD, Aug.
2019, pp. 246–256.
[27]  A. Bojchevski and S. G
## ̈
unnemann, “Certifiable robustness to graph
perturbations,” inProc. of NIPS, 2019, pp. 8317–8328.
[28]  M. Eisen and A. R. Ribeiro, “Optimal wireless resource allocation
with  random  edge  graph  neural  networks,”IEEE Trans. Signal
Process., vol. 68, pp. 2977–2991, Apr. 2020.
[29]  Y. Shenet.al., “Graph neural networks for scalable radio resource
management: Architecture design and theoretical analysis,”IEEE J.
Sel. Areas Commun., vol. 39, no. 1, pp. 101–115, Jan. 2021.
[30]  R.  Liuet.al.,  “User  association  for  millimeter-wave  networks:  A
machine  learning  approach,”IEEE Trans. Commun.,  vol.  67,  no.  7,
pp. 4162–4174, Jul. 2020.
[31]  E.  Tolstayaet.al.,  “Learning  decentralized  controllers  for  robot
swarms  with  graph  neural  networks,”  inProc. Conf. Robot Learn.,
2020, pp. 671–682.
[32]  Q. Li, F. Gama, A. Ribeiro, and A. Prorok, “Graph neural networks
for decentralized multi-robot path planning,” inProc. IEEE/RSJ Int.
Conf. Intell. Robots Syst., Oct. 2020, pp. 1–8.
[33]  F. Gama, E. Tolstaya, and A. Ribeiro, “Graph neural networks for
decentralized controllers,”arXiv preprint arXiv:2003.10280v2, 2020.
[34]  W. Y. B. Lim,et. al., “Federated learning in mobile edge networks:
A comprehensive survey,”IEEE Commun. Surveys Tuts., vol. 22, no.
3, pp. 2031–2063, Apr. 2020.
[35]  M.  Chenet.al.,  “Convergence  time  optimization  for  federated
learning  over  wireless  networks,”IEEE Trans. Wireless Commun.,
vol. 20, no. 4, pp. 2457–2471, Apr. 2021.
[36]  C.   Dinh   et   al.,   “Federated   learning   over   wireless   networks:
Convergence   analysis   and   resource   allocation,”arXiv preprint
arXiv:1910.13067, 2019.
[37]  J. Ren, G. Yu, and G. Ding, “Accelerating DNN training in wireless
federated edge learning system,”IEEE J. Sel. Areas Commun., vol. 39,
no. 1, pp. 219 –232, Jan. 2021.
[38]  S.  Wanget. al.,  “Adaptive  federated  learning  in  resource  con-
strained edge computing systems,”IEEE J. Sel. Areas Commun., vol.
37, no. 6, pp. 1205–1221, Jun. 2019.
[39]  D.  Liuet.al.,  “Wireless  data  acquisition  for  edge  learning:  Data-
importance  aware  retransmission,”IEEE Trans. Wireless Commun.,
vol. 20, no. 1, pp. 406–420, Jan. 2021.
[40]  K. Xuet.al., “How powerful are graph neural networks,” inProc.
Int. Conf. Learning Representation, 2019, pp. 1–17.
[41]  T.  N.  Kipf  and  M.  Welling,  “Semi-supervised  classification  with
graph  convolutional  networks,”  inProc. Int. Conf. Learning Repre-
sentation, Apr. 2017.
[42]  G. Puyet.al., “Unifying local and non-local signal processing with
graph CNNs,”arXiv preprint arXiv:1702.07759, Feb. 2017.
[43]  A. Ben-Tal, L. El Ghaoui, and A. Nemirovski,Robust Optimization,
ser. Princeton Series in Applied Mathematics. Princeton, NJ: Prince-
ton University Press, 2009.

## 16
[44]  E. Wong and J. Z. Kolter, “Provable defenses against adversarial
examples via the convex outer adversarial polytope,” inProc. Int.
Conf. Mach. Learn., 2018, pp. 5283–5292.
[45]  A. Goldsmith,Wireless Communications. New York, NY, USA: Cam-
bridge Univ. Press, 2005.
[46]  S.  Zhanget.al.,  “Fast  Learning  of  graph  neural  networks  with
guaranteed  generalizability:  One-hidden-layer  case,”  inProc. Int.
Conf. Mach. Learn., 2020, pp. 11268–11277.
[47]  S.  Agarwal,  R.  H.  Katz,  S.  V.  Krishnamurthy,  and  S.  K.  Dao,
“Distributed power control in ad hoc wireless networks,” inProc.
IEEE Int. Symp. Pers., Indoor, and Mobile Radio Commun., vol. 2, Oct.
2001, pp. 59–66.
[48]  C.  W.  Sung  and  K.  K.  Leung,  “A  generalized  framework  for
distributed power control in wireless networks,”IEEE Trans. Info.
Theory, vol. 51, no. 7, pp. 2625–2635, July 2005.
[49]  A. Zappone, E. Jorswieck, and A. Leshem, “Distributed resource
allocation  for  energy  efficiency  in  MIMO  OFDMA  wireless  net-
works,”IEEE J. Sel. Areas Commun., vol. 34, no. 12, pp. 3451–3465,
## Dec 2016.
[50]  W.  Sun,  Z.  Yang,  X.  Zhang,  and  Y.  Liu,  “Energy-efficient  neigh-
bor  discovery  in  mobile  ad  hoc  and  wireless  sensor  networks:  A
survey,”IEEE Commun. Surveys Tuts., vol. 16, no. 3, pp. 1448–1459,
## Mar. 2014.
## APPENDIXA
## DUALPROBLEM FORPROBLEM(23)
We reformulate Problem (23) as follows
min
## {
## ̃
## X
v
## ,h
v
## ,
## ˆ
h
v
## , ̃c
v
## ,∆
v
## }
## ˆc
v
## × ̃c
v
## ,(34)
subject to
## ̃c
v
## =h
v
w+b,⇒ρ
v
∈R(34a)
## ˆ
h
v
## = ˆa
v
x
v
θ+ˆa
v
## ̃
## X
v
θ,⇒α
v
## ∈R
## 1×D
## (34b)
## 0≤
## ̃
## X
v
[u,j]≤1,∀u∈N(v),j∈{1,2,..,p},
## ⇒Ψ
## −
v
## ,Ψ
## +
v
## ∈R
|N(v)|×p
## (34c)
## ||
## ̃
## X
v
## [u,j]−
## ˆ
## X
v
## [u,j]||≤∆
v
[u,j],∀u∈N(v),
j∈{1,2,..,p},⇒Υ
## +
v
## ,Υ
## −
v
## ∈R
|N(v)|×p
## (34d)
p
## ∑
j=1
## ∆
v
## [u,j]≤q
vu
,∀u∈N(v),⇒β
v
## ∈R
|N(v)|
## (34e)
h
v
## [i] =
## ˆ
h
v
[i],∀i∈I
## +
v
## ,h
v
[i] = 0,∀i∈I
## −
v
## ,(34f)
h
v
[i]≥0,∀i∈I
v
## ,⇒τ
v
## ∈R
## 1×D
## (34g)
h
v
## [i]≥
## ˆ
h
v
[i],∀i∈I
v
## ,⇒μ
v
## ∈R
## 1×D
## (34h)
h
v
## [i](u
v
## [i]−l
v
## [i])≤u
v
## [i](
## ˆ
h
v
## [i]−l
v
[i]),∀i∈I
v
## .
## ⇒λ
v
## ∈R
## 1×D
## (34i)
Note  that  constraint  (34f)  can  be  simply  eliminated  from
the optimization. Then the dual problem of Problem (34) is
given by
max
## {ρ
v
## ,α
v
## ,Ψ
## +
v
## ,Ψ
## −
v
## ,Υ
## +
v
## ,Υ
## −
v
## ,β
v
## ,τ
v
## ,μ
v
## ,λ
v
## }
## −ρ
v
b
## −
## D
## ∑
i=1
α
v
## [i](ˆa
v
x
v
θ)[i]−
## ∑
u∈N(v)
p
## ∑
j=1
## Ψ
## +
v
## [u,j]
## +
## ∑
u∈N(v)
p
## ∑
j=1
## ˆ
## X
v
[u,j](Υ
## −
v
[u,j]−Υ
## +
v
## [u,j])
## −
## ∑
u∈N(v)
q
vu
β
v
## [u] +
## ∑
i∈I
v
λ
v
## [i]u
v
## [i]l
v
## [i],(35)
subject to
β
v
[u]≥Υ
## +
v
[u,j] +Υ
## −
v
[u,j],∀u∈N(v),j∈{1,2,..,p},
## (35a)
## ˆa
## T
v
α
v
θ
## T
## =Ψ
## +
v
## −Ψ
## −
v
## +Υ
## +
v
## −Υ
## −
v
## ,(35b)
ρ
v
## =−ˆc
v
## ,(35c)
α
v
## [i] =λ
v
## [i]u
v
## [i]−μ
v
[i],∀i∈I
v
## ,(35d)
## (ρ
v
w
## T
## )[i] =λ
v
## [i](u
v
## [i]−l
v
## [i])−τ
v
## [i]−μ
v
[i],∀i∈I
v
## (35e)
α
v
[i] = 0,∀i∈I
## −
v
## ,α
v
## [i] = (ρ
v
w
## T
)[i],∀i∈I
## +
v
## ,(35f)
## Ψ
## +
v
## ,Ψ
## −
v
## ,Υ
## +
v
## ,Υ
## −
v
## ,β
v
## ,τ
v
## ,μ
v
## ,λ
v
## 0.(35g)
We know that eitherλ
v
orτ
v
## +μ
v
must be zero, which
correspond  to  upper  and  lower  bound  ofh
v
,  respectively.
According to (35e), ifλ
v
[i] = 0, then we have
## (ρ
v
w
## T
## )[i] =−τ
v
## [i]−μ
v
## [i]⇒τ
v
## [i] +μ
v
## [i] = [(ρ
v
w
## T
## )[i]]
## −
## .
Similarly, ifτ
v
## [i] +μ
v
## [i] = 0,
λ
v
## [i](u
v
## [i]−l
v
## [i]) = [(ρ
v
w
## T
## )[i]]
## +
## .
Therefore,  we  haveλ
v
## [i]  =  [(ρ
v
w
## T
## )[i]]
## +
## /(u
v
## [i]−l
v
## [i]).
Combined  (35c),  the  following  term  in  the  objective  func-
tion  of  Problem  (35)  can  be  rewritten  asλ
v
## [i]u
v
## [i]l
v
## [i]  =
u
v
## [i]l
v
## [i]
u
v
## [i]−l
v
## [i]
## [ˆc
v
w[i]]
## −
,which is constant.
To  further  simplify  the  objective  function  of  Problem
(35), we introduce a new vector,φ
v
## ∈[0,1]
## D
, which satisfies
μ
v
## [i] =φ
v
## [i][(ρ
v
w
## T
## )[i]]
## −
. Therefore, constraint (35d) can be
rewritten as
α
v
## [i] =λ
v
## [i]u
v
## [i]−μ
v
## [i]
## =
u
v
## [i]
u
v
## [i]−l
v
## [i]
## [(ρ
v
w
## T
## )[i]]
## +
## −φ
v
## [i][(ρ
v
w
## T
## )[i]]
## −
## .
## (36)
Similarly,  we  introduce  a  new  matrix,Θ
v
## ∈[0,1]
|N(v)|×p
## ,
which satisfies the following equations
## 
## 
## 
## 
## 
## 
## 
## 
## 
## Ψ
## +
v
[u,j] =Θ
v
## [u,j][(ˆa
## T
v
α
v
θ
## T
## )[u,j]]
## +
## ,
## Ψ
## −
v
[u,j] =Θ
v
## [u,j][(ˆa
## T
v
α
v
θ
## T
## )[u,j]]
## −
## ,
## Υ
## +
v
[u,j] = (1−Θ
v
## [u,j])[(ˆa
## T
v
α
v
θ
## T
## )[u,j]]
## +
## ,
## Υ
## −
v
[u,j] = (1−Θ
v
## [u,j])[(ˆa
## T
v
α
v
θ
## T
## )[u,j]]
## −
## .
In this way, constraint (35a) can be rewritten asβ
v
## [u]≥(1−
## Θ
v
## [u,j])|(ˆa
## T
v
α
v
θ
## T
)[u,j]|.Based on the above transforma-
tion, we know thatΘ
v
## [u,j]≥1−β
v
## [u]/|(ˆa
## T
v
α
v
θ
## T
## )[u,j]|,
and the following term in the objective function of Problem
(35) can be rewritten as
## ˆ
## X
v
[u,j](Υ
## −
v
[u,j]−Υ
## +
v
[u,j])−Ψ
## +
v
## [u,j] =
## −
## ˆ
## X
v
## [u,j](ˆa
## T
v
α
v
θ
## T
)[u,j]−Θ
v
## [u,j]ε
v
## [u,j],
## (37)
where
ε
v
## [u,j] = (1−
## ˆ
## X
v
## [u,j])[(ˆa
## T
v
α
v
θ
## T
## )[u,j]]
## +
## +
## ˆ
## X
v
## [u,j][(ˆa
## T
v
α
v
θ
## T
## )[u,j]]
## −
## .
## (38)
In fact, (37) can be transformed into a more tractable form.
## When(ˆa
## T
v
α
v
θ
## T
)[u,j]>0,  if
## ˆ
## X
v
## [u,j]  =  1,ε
v
## [u,j]  =  0
holds. Similarly, if
## ˆ
## X
v
## [u,j] = 0,ε
v
## [u,j] = (ˆa
## T
v
α
v
θ
## T
## )[u,j].
Under  this  condition,  to  maximize  the  objective  function,
## Θ
v
[u,j]should be set as its lower bound and

## 17
ε
v
[u,j]Θ
v
## [u,j] = (ˆa
## T
v
α
v
θ
## T
## )[u,j]{1−
β
v
## [u]
## |(ˆa
## T
v
α
v
θ
## T
## )[u,j]|
## }
## =ε
v
## [u,j]−β
v
## [u].
## (39)
Similar analysis can be conducted when(ˆa
## T
v
α
v
θ
## T
## )[u,j]<
-   Overall,   we   haveε
v
[u,j]Θ
v
[u,j]   =   max{ε
v
## [u,j]−
β
v
[u],0},Ω
v
[u,j].Therefore, (37) can be rewritten as
## ˆ
## X
v
[u,j](Υ
## −
v
[u,j]−Υ
## +
v
[u,j])−Ψ
## +
v
## [u,j]
## =−
## ˆ
## X
v
## [u,j](ˆa
## T
v
α
v
θ
## T
## )[u,j]−max{ε
v
## [u,j]−β
v
## [u],0},
## =−tr[
## ˆ
## X
## T
v
## (ˆa
## T
v
α
v
θ
## T
## )]−||Ω
v
## ||
## 1
## ,
where  tr(·)indicates  the  trace  of  the  input  matrix.  Based
on  the  above  transformations,  Problem  (35)  finally  can  be
transformed into Problem (24) in Section 4.3.
## APPENDIXB
## SOLUTION FORPROBLEM(26)
Problem (26) can be reformulated as
min
## {β
v
## 0,
## ˆ
## Ω
v
## 0}
## ∑
u∈N(v)
p
## ∑
j=1
## ˆ
## Ω
v
## [u,j] +
## ∑
u∈N(v)
q
vu
β
v
## [u]−const,
## (40)
subject to
## ˆ
## Ω
v
## [u,j]≥ε
v
## [u,j]−β
v
[u],∀u∈N(v),j∈{1,2,..,p},
## (40a)
const=c
v
b+
## ∑
i∈I
v
u
v
## [i]l
v
## [i]
u
v
## [i]−l
v
## [i]
## [c
v
w[i]]
## −
## −
## D
## ∑
i=1
α
v
## [i](ˆa
v
x
v
θ)[i]−tr[X
## T
v
## (ˆa
## T
v
α
v
θ
## T
## )].(40b)
The dual problem of Problem (40) is given by
max
## B
v
## ∑
u∈N(v)
p
## ∑
j=1
ε
v
[u,j]B
v
## [u,j]−const,(41)
subject to (40b),
## 0≤B
v
[u,j]≤1,∀u∈N(v),j∈{1,2,..,p},(41a)
p
## ∑
j=1
## B
v
## [u,j]≤q
vu
,∀u∈N(v).(41b)
The optimal solution of the above problem is very obvious.
Specifically, forB
v
[u,:], its optimal solution is obtained by
settingB
v
[u,j]corresponding to the top-q
vu
largest entries
inε
v
[u,:]as 1 and others as 0.
BecauseB
v
is  the  dual  variable  corresponding  to  con-
straint (40a), the following equation holds
## B
v
## [u,j](ε
v
## [u,j]−β
v
## [u]−
## ˆ
## Ω
v
## [u,j]) = 0,
∀u∈N(v),j∈{1,2,..,p}.
## (42)
IfB
v
## [u,j] = 1,
## ˆ
## Ω
v
## [u,j] =ε
v
## [u,j]−β
v
[u]holds, which indi-
cates thatε
v
## [u,j]−β
v
[u]≥0. Meanwhile,B
v
## [u,j] = 1also
means  thatε
v
[u,j]is  among  the  top-q
vu
largest  entries  in
ε
v
## [u,:]. Therefore,β
v
[u]is no larger than all top-q
vu
largest
entries inε
v
[u,:]. Similarly, ifε
v
## [u,j]−β
v
## [u]−
## ˆ
## Ω
v
## [u,j]6= 0,
it must be the case that
## ˆ
## Ω
v
## [u,j] = 0andε
v
## [u,j]−β
v
## [u]<0.
According to (42),B
v
[u,j]must equal to 0, which suggests
thatε
v
[u,j]is  not  among  the  top-q
vu
largest  entries  in
ε
v
[u,:]under  this  condition.  Therefore,β
v
[u]should  be
larger  than  all  theε
v
[u,j]that  is  not  among  the  top-q
vu
largest entries inε
v
[u,:]. Overall, the solution ofβ
v
[u]is the
q
vu
-largest entry inε
v
## [u,:].

## 1
## Learning Decentralized Wireless Resource
Allocations with Graph Neural Networks
Zhiyang WangMark EisenAlejandro Ribeiro
Abstract—We consider the broad class of decentralized optimal
resource  allocation  problems  in  wireless  networks,  which  can
be  formulated  as  a  constrained  statistical  learning  problems
with  a  localized  information  structure.  We  develop  the  use  of
Aggregation Graph Neural Networks (Agg-GNNs), which process
a sequence of delayed and potentially asynchronous graph aggre-
gated state information obtained locally at each transmitter from
multi-hop  neighbors.  We  further  utilize  model-free  primal-dual
learning methods to optimize performance subject to constraints
in the presence of delay and asynchrony inherent to decentralized
networks. We demonstrate a permutation equivariance property
of  the  resulting  resource  allocation  policy  that  can  be  shown  to
facilitate  transference  to  dynamic  network  configurations.  The
proposed framework is validated with numerical simulations that
exhibit  superior  performance  to  baseline  strategies.
Index Terms—Resource allocation, decentralized, graph neural
networks,  deep  learning
## I.  INTRODUCTION
Rapid growth of user demand and number of access devices
strains the ability of wireless systems to meet quality of service
requirements.  This  challenge  calls  for  the  use  of  optimal
resource allocation policies that make the best possible use of
available bandwidth and power resources [3]. Optimal policies
are, however, intractable to find in all but the simplest scenarios.
In practice, heuristics that try to approximate optimal policies
are used instead in both convex and non-convex conditions; see,
e.g., [4]–[10]. Recent years have seen increasingly successful
attempts at usinglearnedheuristics where a model is trained
to find good resource allocations. Learned heuristics can often
outperform designed heuristics but they also have some other
advantages.  They  are  computationally  less  costly  [11]–[13].
They  can  learn  from  interactions  with  the  environment  and
are  therefore  not  necessarily  reliant  on  access  to  channel
and  rate  models  [14]–[16].  And,  if  the  parametrization  is
suitably chosen, they can scale to networks with large numbers
of  transceivers  [17]–[27].  In  this  paper  we  explore  a  fourth
potential  advantage  of  learned  heuristics:  The  feasibility  of
distributed implementations.
In distributed resource allocation policies transceivers have
knowledge  of  their  local  radio  environment  only  and  make
local decisions based on this information. Distributed policies
have been recognized as a necessity since the early days of
power  control  [28,  Ch.  6]  given  the  rapid  channel  changes
that  are  characteristics  of  wireless  communications.  In  their
Supported by Intel Science and Technology Center for Wireless Autonomous
Systems  and  ARL  DCIST  CRA  W9111NF-17-2-0181.  Z.  Wang  and  A.
Ribeiro  are  with  the  Department  of  Electrical  and  Systems  Engineering,
University of Pennsylvania, PA, email: {zhiyangw, aribeiro}@seas.upenn.edu.
M. Eisen is with Intel Corporation, Hillsboro, OR, email: mark.eisen@intel.com.
Preliminary results presented in [1], [2].
simplest incarnations, distributed policies map local information
to individual node decisions; see e.g, [29], [30]. In their more
involved versions, distributed policies exchange information
with  neighboring  nodes  and  base  their  decisions  on  an  aug-
mented space that includes their observations and the messages
they receive from neighbors [31].
This  evolution  from  leveraging  purely  local  information
towards leveraging information from neighboring agents can
also  be  seen  in  learned  policies.  The  development  of  data-
driven  policies  that  exploit  local  information  [32]–[36]  has
led  to  the  development  of  data-driven  policies  that  further
incorporate information from nearby agents [37]–[40]. Existing
works on decentralized resource allocation, however, largely
ignore  the  global  structure  of  the  wireless  system  beyond
nodes’ immediate neighbors. They, moreover, do not address
the inevitability of information delay and asynchrony between
devices. These environmental factors motivate a learning ap-
proach that can tolerate delays, operate without synchrony, and
leverage information beyond a node’s immediate neighborhood.
The main contribution of this paper is to develop techniques for
learning decentralized policies with these three characteristics.
Specifically,  we  develop  a  scalable  and  learning-based
approach for solving a broad class of decentralized resource
allocation  problems  in  which  a  global  network  utility  is
optimized subject to system constraints. We leverage the tools
of unsupervised learning to design localized resource policies
that  optimize  performance  and  adhere  to  given  constraints
in  realistic  decentralized  environments  subject  to  delay  in
information  exchanges  and  asynchronous  working  clocks.
In  particular,  we  propose  the  use  of  Aggregation  Graph
Neural Networks (Agg-GNNs) [41], which utilize successive
information  exchanges  between  neighboring  nodes  to  allow
devices to locally accumulate global network state information.
The  multiple  layers  of  processing  delayed  information  after
signal  aggregations  in  Agg-GNNs  allow  the  gathering  of
correlated  spatial  and  temporal  information  of  the  global
wireless network, which is also the main distinction between
general graph neural networks [41] and our Agg-GNN method.
In Agg-GNNs, graph shift operations capture the asynchronous
states of communication links and device nodes of the global
network in a manner that is invariant to permutations of the
network. Because the local policy is common among network
nodes,  the  proposed  architecture  can  be  implemented  in  a
manner that is invariant to network size and thus permitting
a  transference  to  larger  networks.  This  is  indeed  of  critical
importance in learning applications of wireless systems, where
only fixed networks of limited size may be available at the time
of training but systems may change frequently during execution.
arXiv:2107.01489v2  [eess.SP]  29 Mar 2022

## 2
We  note  the  recent  use  of  alternative  graph  neural  network
architectures in approximating distributed resource allocation
policies [22]–[24] in a stricter class of problems, disregarding
potential existence of constraints, delay, and asynchrony. The
architecture of Agg-GNN has been successfully implemented
in other scenarios, e.g. robot swarming contrl [42] while here
we consider a novel problem setting in wireless communication
networks. Different from our previous works [1] [2], we make
an extension to consider a general decentralized, asynchronous
resource allocation scenario and we further consider a more
practical correlated channel model.
The  proposed  Agg-GNN  architecture  contains  important
structural properties that allow for decentralized implementation
and  network  transference,  though  the  filter  weights  must
be  carefully  trained  to  optimize  performance  and  satisfy
constraints.  We  utilize  an  unsupervised,  model-free  method
that can optimize generic resource allocation problems subject
to  the  environmental  limitations  of  decentralized  network
architectures. Our main contributions are as follows:
## •
We  introduce  the  Aggregation  Graph  Neural  Networks
(Agg-GNNs) to parameterize a local decentralized policy
for  general  constrained  resource  allocation  problems.
The  Agg-GNN  successively  aggregates  global  network
information at each node, either through synchronous or
asynchronous communications.
•We establish the permutation equivariance of the optimal
Agg-GNN  resource  allocation  policy,  which  facilitates
transference of the learned Agg-GNN to other networks
of varying size.
•We adapt the primal-dual learning method to operate in the
an asynchronous and model-free manner for training Agg-
GNNs to solve constrained resource allocation problems
without explicit model knowledge.
•We perform  extensive numerical  analysis of  the  perfor-
mance and transference of the Agg-GNN in a classical
power allocation problem, in which we demonstrate that
superior performance of the proposed framework relative
to existing baselines.
The  rest  of  this paper  is  organized as  follows.  In  Section
II,  we  introduce  the  general  problem  formulation  of  decen-
tralized wireless resource allocation problems and address the
problem by parameterizing the policies with statistical learning
techniques.  We  further  give  some  specific  examples  in  this
formulation. In Section III, we propose the formulation of Agg-
GNN method to parameterize the policies. We investigate the
important property of permutation equivariance of Agg-GNN
with respect to the input graph structure in Section IV. Section
V gives the model-free primal-dual training method of Agg-
GNN. Section VI shows results from numerical simulations
that demonstrate the performance of our proposed Agg-GNN
can outperform existing state-of-the-art strategies, as well as
the verification of transference.
## II.  PROBLEMFORMULATION
We  consider  a  cooperative  wireless  system  containingm
transmitters andnreceivers. Each transmitteri∈{1,2,...,m}
is paired with a single receiverr(i)∈{1,2,...,n}. Multiple
transmitters  may  be  paired  with  the  same  receiver—e.g.  a
t=0102030405060
## ...
## T
## 1
Fig. 1: Illustration of multi-level time scale and asynchronous
operating times. The x-axis ticks reflect time instances in which
the  channel  state  changes.  Colored  markers  reflect  the  time
periods  in  which  three  asynchronous  nodes  update  resource
levels and send state information to neighbors. Working clocks
may differ in both periodicity and offset.
cellular uplink—or can be individually paired with a unique
receiver—e.g.  an  ad-hoc  or  device-to-device  network.  Note
that these are two generic network structures that can be used
to define other specific network scenarios. The channel state
at  discrete  time  instancet∈Zis  characterized  by  a  matrix
H(t)∈R
m×m
## +
whose element|h
ij
(t)|:= [H(t)]
ij
stands for
the channel condition between transmitteriand receiverr(j). In
addition to the channel state between a transmitter and receiver,
we additionally consider transmitter, or node, states represented
byx(t)∈R
m
, wherex
i
## (t) := [x(t)]
i
is the application state
of thei-th node at timet, e.g. the current arrival rate of traffic,
queue length, and the state of a control system in operation at
the device. We consider a fast fading environment, in which
both  the  channel  stateH(t)and  node  statex(t)randomly
vary  overt.  We  usem(H,x)to  represent  the  probability
distribution  of  the  joint  stochastic  process{H(t),x(t)}
t∈Z
## .
This distribution is assumed stationary. The fading stateH(t)
may reflect, e.g., shadowing phenomena following a log-normal
distribution, while the node statex(t)may reflect, e.g., packet
arrivals following a Poisson distribution.
In a decentralized network setting, frequent communication
overhead is required to keep all the network nodes operating
under  a  synchronous  clock  without  a  central  controller.  We
design  resource  allocation  policies  for  the  more  general
asynchronous scenarios by modeling heterogeneous working
patterns for each node. The working status of each node varies
relative  to  the  more  granular  reference  time  indext∈Z.
More specifically, we denote the set of active nodes at time
tasA(t)∈ {1,2,...,m}.  This  indicates  that  only  nodes
i∈ A(t)can  take  actions,  such  as  sending  information  to
neighboring nodes, and make decisions, such as updating its
resource allocation strategy. In Figure 1 we show an example
of  this  asynchronous  structure.  The  timeT
i
between  active
time indexes for a nodeireflects the time scale at which it
makes resource allocation decisions.
Technically, the matrixH(t)can be dense as there exists
a  measurable  channel  state  between  all  active  wireless  de-
vices.  However  in  practical  large  network  setting,  unpaired
transmitters and receivers are more likely to be too far from
each other to cause interference, which results in negligible
channel quality between them. We thus consider sparse forms
ofH(t)by  imposing  a  threshold  valueη
## 0
.  Therefore,  for  a
specific nodeiwe focus on the set of active nodes that may
cause  non-negligible  interference  to  its  signal  transmission
and  subsequently  define  the  neighborhood  of  nodeias
## N
i
(t) ={[H(t)]
ij
## ≥η
## 0
,j∈A(t)}. Furthermore, we define a

## 3
sparsifying matrix asQ(t)∈{0,1}
m×m
, with[Q(t)]
ij
## = 1if
j∈N
i
(t)and 0 otherwise. The sparsity ofQ(t)may reflect
the  channel  measurement  bandwidth  of  a  device.  We  then
consider  a  limited  channel  state  matrix
## ̃
H(t)defined  as  the
element-wise product
## ̃
H(t) :=H(t)◦Q(t).(1)
We note that this
## ̃
H(t)incorporates both current channel state
as well as the asynchronous working patterns of neighboring
nodes. Therefore it can represent actual communicating devices
at each time slot.
A receiverr(i)can also receive signals from larger neigh-
borhoods with some delay—e.g. the signal of its neighbors’
neighbors  can  be  received  after  one  additional  time  step.
Recursively, we can then define nodei’sk-hop neighborhood as
## N
k
i
## (t) :={j
## ′
## ∈N
j
(t−k+1),j∈N
k−1
i
(t)∩A(t)}. Based on
this notation, we define locally available observations at nodei
to include states that can either be observed directly or obtained
through delayed information exchanges with neighboring nodes
j∈N
i
(t). Locally available history information collected at
nodeiat timettherefore can be defined as
## H
i
## (t) :=
## K−1
## ⋃
k=0
## {
[H(t−k+ 1)]
jj
## ′
## ,[x(t−k)]
j
## ′
## |(2)
j∈N
k−1
i
## (t),j
## ′
## ∈N
k
i
## (t)
## }
## .
We limit the complexity of information exchanges in(2)by
setting  the  maximal  neighborhood  range  asKand  channel
thresholdη
## 0
, which directly influence the amount of informa-
tion contained inH
i
## (t).
Our   goal   is   to   determine   a   local   resource   allocation
policyp
i
## (H
i
(t))as  a  mapping  of  a  node’s  local  history
information  to  an  instantaneous  resource  allocation  under
some  specific  constraints  for  each  nodei.  When  each  node
is  allocated  with  resource  under  this  mapping  at  timet,
we  can  denote  all  the  decisions  together  asP(H(t)) =
## [p
## 1
## (H
## 1
## (t)),p
## 2
## (H
## 2
## (t)),...,p
m
## (H
m
(t))].  Together  with  sys-
tem  state  pair(H(t),x(t)),  a  collection  of  instantaneous
performance feedbacksf(P(H(t)),H(t),x(t))are observed.
Fast  variations  in  channel  and  node  states  indicates  that  we
need to design with respect to a long term average performance,
which can be evaluated as an expectation with respect to the
channel and node states. Therefore, we definer∈R
m
as the
expected reward under the decision setP(H)over all random
states, i.e.,
r:=E[f(P(H),H,x)]  =
## ∫
f(P(H),H,x)dm(H,x).
## (3)
Here  the  expectation  is  taken  over  both  the  current  random
statesH,xand the history state informationHas determined
by  the  probability  distributionm(H,x)of  the  stochastic
process{H(t),x(t)}
t∈Z
.  Observe  that  since  the  process  is
stationary,  the  expectation  in(3)is  independent  of  the  time
indextand for that reason we have dropped the time index.
The optimal policy is the one that maximizes a global utility
u
## 0
## :R
m
→Rwhile  satisfying  a  set  of  system  constraints
u:R
m
## →R
q
with respect to the long term rewardrin(3).
With all the notations above, the optimal resource allocation
policyP
## ∗
(H)and associated average rewardsr
## ∗
are given by:
## [P
## ∗
(H),r
## ∗
] :=  argmax
P(H),r
u
## 0
## (r)
s.t.r=E[f(P(H),H,x)],
u(r)≥0,P(H)∈P.
## (4)
The joint reward functionfis often non-convex, which makes
the solution of(4)intractable. Heuristic methods are often used
to find local stationary points of(4), e.g. [31], but necessarily
require  explicit  model  knowledge.  In  our  proposed  policy,
we  implement  a  data-driven  method  to  update  the  resource
allocation  strategy  based  on  the  observations  from  previous
policy. With no prior knowledge of the model, we can consider
this as a constrained statistical learning problem. The resource
allocation function for each nodep
i
## (H
i
)can be substituted
with  a  common  functionφ(H
i
,A),  whereφis  a  vector-
valued function family with input a shared parameterA∈R
s
## .
WithΦ(H,A) = [φ(H
## 1
,A),φ(H
## 2
,A),...,φ(H
m
,A)], the
optimization problem (4) therefore can be reformulated as
## [A
## ∗
## ,r
## ∗
] :=  argmax
## A,r
u
## 0
## (r)
s.t.r=E[f(Φ(H,A),H,x)],
u(r)≥0.
## (5)
The benefits of reformulating the problem as(5)is that the
solution set is now a variableAwith controllable dimension
s, instead of dense sets containingHandx. Furthermore, the
function is shared across all the nodes and therefore requires
the  optimization  of  only  a  single  parameterA.  This  avoids
the  need  for  learning  a  separate  policy  for  each  node  and
improves the optimization efficiency as well as permitting a
transferability of the designed policy to new network nodes.
The constraintP(H)∈ Phas been removed for this can be
easily achieved by a projection operation onφ(H
i
,A). It can
be shown, in fact, that selecting an appropriate function family,
such as Fully Connected Neural Networks (FCNNs), with a
large enough parameter dimensionscan make the problems
in(4)and(5)almost the same [36]. However, if we choose to
employ a FCNN, the dimensionsneeded would grow linearly
with  the  wireless  network  size.  Moreover,  traditional  neural
networks  are  not  suited  for  parameterizing  a  policyp
i
## (H
i
## )
for each node whose inputH
i
is of varying dimension—that
is, the amount of neighborhood information collected at each
node varies across nodes and network topologies.
In this paper, we propose to use Aggregation Graph Neural
Networks (Agg-GNNs) over random edge graphs which can
scale well and find good solutions to(5)in larger networks
with limited parameters. The constrained resource allocation
problem  considered  in  this  paper  may  capture  any  type  of
resource, such as power, time slots or frequency bands. Each
of these resource unit structures can be encoded in the neural
network architecture and therefore can be allocated with our
method.  We  proceed  to  present  some  examples  of  practical
resource allocation problems which can be written in the form
of(4)before  we  introduce  the  formulation  of  graph  neural
networks in the following section.

## 4
## Remark  1
It is customary to assume that the state variables
H(t),x(t)are independent and identically distributed (i.i.d.).
We  remove  that  assumption  here  and  allow  for  correlated
channel models. In the numerical experiments of Section VI
we adopt a Rayleigh fading model in whichh
ij
(t)is a complex
normal with zero mean, varianceσ
## 2
, and uncorrelated real and
imaginary parts. The channel’s coherence is described by an
innovation factorδ. Formally, letw
ij
(t)be an i.i.d. sequence
of complex normal random variables with meanE[w
ij
## (t)] = 0
and with real and imaginary parts that satisfyE[Re(w
ij
## (t))
## 2
## ] =
E[Im(w
ij
## (t))
## 2
## ] =σ
## 2
andE[Re(w
ij
(t))Im(w
ij
## (t))] = 0.
Then, the channelh
ij
(t)evolves according to
h
ij
## (t+ 1) =
## √
1−δ h
ij
## (t) +
## √
δ w(t+ 1).(6)
The  innovation  factorδcontrols  the  rate  of  change  of  the
channel  absolute  values|h
ij
(t)|that  form  the  entries  of  the
matrixH(t). Whenδ= 1channel realizations are i.i.d., and
whenδ= 0channel realizations are constant. Since our goal
is to design policies that take advantage of global information
(see Section III), this will play a role in observed performance.
We  expect  smallerδto  lead  to  problems  where  our  learned
policies perform better. Our numerical experiments corroborate
that this is true (see Section VI-A.).
## A.  Examples
1)  Dynamic Power Allocation in AWGN Channels:Trans-
mitters communicate with associated receivers over a shared
AWGN  channel.  The  common  objective  is  to  maximize  the
sum  of  the  channel  capacity  of  each  receiver  under  noise
and  interference.  Channel  stateHcharacterizes  the  channel
condition of each possible link while the node statextakes
no effect. The instantaneous sum rate can be written as
f
i
(P(H),H,x) = log
## 
## 
## 
## 1 +
## |h
ii
## |
## 2
p
i
## (H
i
## )
## 1 +
## ∑
j∈N
i
## |h
ij
## |
## 2
p
j
## (H
j
## )
## 
## 
## 
## (7)
The  utility  function  can  be  set  asu
## 0
## (r) =r
## T
## 1oru
## 0
## (r) =
## ∑
m
i=1
log(r
i
## )
if fairness is considered. The constraint function
can be used to set a lower boundc
min
for the sum capacity,
i.e.u(r) =r−c
min
## ≥0.
2)  Dynamic Power Allocation with User Demands:When
considering  the  data  arrival  rate  of  each  node,xcan  be
incorporated to form the utility and constraint functions as
f
i
(P(H),H,x) = log
## 
## 
## 
## 1 +
## |h
ii
## |
## 2
p
i
## (H
i
## )
## 1 +
## ∑
j∈N
i
## |h
ij
## |
## 2
p
j
## (H
j
## )
## 
## 
## 
## −x
i
## .
## (8)
Therefore,  the  common  utility  function  can  be  defined  as
u
## 0
## (r) =r
## T
## 1+x
## T
1while the constraint function is defined
asu(r) =r
## T
## 1≥0.
3)  Distributed  Random  Access:In  wireless  local  area
networks  and  cellular  systems,  transmitters  contend  to  get
the access to a common access point (AP). The is commonly
done in a distributed manner via random access. Consider a
functionqwith binary output that determines channel access
decision based on transmission powers and channel states. The
actual transmission rate for transmitteridepends upon whether
or not collisions have occurred and can be written as
f
i
## (P(H),H)
## =c
i
## (h
i
## ,p
i
## (H
i
## ))q(p
i
## (H
i
## ),h
i
## )
## ∏
j6=i
## (1−q(p
j
## (H
j
## ),h
j
## )),(9)
where the functionc
i
## (h
i
## ,p
i
## (H
i
))defines the transmission rate,
the exact form of which is determined by the physical layer.
The  utility  functionu
## 0
## (r) =r
## T
1is  set  as  the  sum  of  the
actual transmission rates. The constraint function can be set
asu(r) =r
## T
## 1≥0.
## III.  AGGREGATIONGRAPHNEURALNETWORKS
To  paramaterize  the  power  allocation  policyP(H)in  a
manner that supports distributed decision making, we consider
the  use  of  a  localized  deep  learning  architecture  called  the
Aggregation  Graph  Neural  Network  (Agg-GNN).  We  begin
by  re-contextualizing  the  wireless  state  variablesHandx
as  states  on  a  collection  of  random  time-varying  graphs.
Consider a graphG:={V,E}with nodesV:={1,2,...,m}
corresponding to themtransmitters in the wireless network and
edgesE:={(i,j)|i,j= 1,2,...,m},  where  the  weighted
edge(i,j)corresponds to the strength of the channel between
a transmitteriand receiverr(j). From here, we may reinterpret
x(t) = [x
## 1
## ;x
## 2
## ;...;x
m
](t)as a signal supported on the nodes
and the sparse channel matrix
## ̃
## H(t)
as the weighted adjacency
matrix  of  a  graphG(t).  We  note  that  this  graph  structure
considers both current channel condition and the asynchronous
activation  patterns  of  each  node.  In  graph  signal  processing
literature,  the  matrix
## ̃
H(t)is  called  a  graph  shift  operator
## (GSO) [43].
## A.  Wireless Graph Aggregation Sequence
The basis of the Agg-GNN parameterization comes from a
graph diffusion, or aggregation, operation. A graph aggregation
of the node statesx(t)can be represented with an application
of the GSO matrixH(t), i.e.,
y
## (1)
## (t) :=
## ̃
## H(t)x(t−1).(10)
Observe  that  thei-th  element  ofy
## (1)
(t)in(10)can  be
obtained  locally  at  nodeiby  a  weighted  aggregation  of
node  state  information  from  its  immediate  neighbors,  i.e.
y
## (1)
i
## (t) =
## ∑
j∈N
i
## (t)
## |h
ij
## (t)|x
j
(t−1).  The  aggregated  signal
y
## (1)
(t)can  be  further  aggregated  at  next  transmission  step
t+ 1, corresponding to another graph shift operation
## ̃
## H(t+ 1).
The  resulting  aggregated  signal  is  given  byy
## (2)
## (t+ 1) =
## ̃
## H(t+ 1)y
## (1)
## (t) =
## ̃
## H(t+ 1)
## ̃
H(t)x(t−1). AfterKsuccessive
transmissions, we can obtain a sequence of shifted graph signals
y
## (0)
## (t),y
## (1)
## (t),...,y
## (K−1)
(t), wherey
## (0)
(t) :=x(t)and the
following elements defined as
y
## (k)
## (t) :=
## ̃
## H(t)y
## (k−1)
## (t−1) =
## [
k−1
## ∏
t
## ′
## =0
## ̃
## H(t−t
## ′
## )
## ]
x(t−k).
## (11)
We  again  emphasize  that  thei-th  element  of  any  aggregate
y
## (k)
(t)can be obtained locally by nodeioverktime steps

## 5
solely through local exchanges with its immediate neighbors
j∈N
i
## (t
## ′
## )fort
## ′
∈{t−k+ 1,...,t}. Thus we consider the
local aggregation sequence held at nodeias
y
i
## (t) = [y
## (0)
i
## (t);y
## (1)
i
## (t);...;y
## (K−1)
i
## (t)].(12)
We  cally
i
(t)in(12)thewireless  aggregation  sequence
collected  by  nodei,  as  the  elements  successively  collect
information of the active node and channel state information
of  the  global  wireless  network.  Further  observe  thaty
i
## (t)
is  constructed  using  precisely  the  local  delayed  information
structureH
i
(t)defined in(2)and thus can be used as an input
to a local allocation policyφ(H
i
,A). This aggregated signal
sequence  also  reflects  the  topology  information  because  the
components of the time sequence depend on the graph structure.
Thek-th element corresponds to the aggregated information
fromk-hop neighbors. We further notice that each active node
transmits  its  aggregated  information  once  per  time  slot  as
an  overhead  message.  While  inactive  nodes  cannot  transmit
signals,  they  can  still  receive  aggregated  information  which
can be forwarded to their neighboring nodes during their next
active phase.
## B.  Graph Neural Networks
The resulting Agg-GNN resource allocation policy can be
computed by nodeifrom its local aggregation sequencey
i
## (t).
Observe that, afterK−1successive aggregations over the wire-
less network, each node obtains a local temporally structured
sequence of state information that captures the fading channel
patterns of both its immediate neighborhood and delayed fading
channel  patterns  of  the  global  network.  Given  the  temporal
structure  ofy
i
(t),  we  implement  a  standard  Convolutional
Neural Network (CNN) architecture withLlayers. Formally,
the architecture begins with a linear transformation to produce
an  intermediate  output,  which  is  followed  by  a  pointwise
nonlinear  function.  By  applying  this  procedure  recursively,
for nodeiat thel-th layer we can get
y
il
## =σ
l
## [v
il
## ] =σ
l
## [A
l
y
i(l−1)
## ].(13)
Consider multiple features per layer, the output of thel−1-th
layer  can  be  written  as  a  combination  of  feature  sequences:
y
i(l−1)
## := [y
## 1
i(l−1)
## ;...;y
## F
l−1
i(l−1)
],  whereF
l−1
represents  the
number  of  features  in  thel−1-th  layer.  Likewise,  the
intermediate   output   of   thel-th   layer   can   be   written   as
v
il
## := [v
## 1
il
## ;...;v
## F
l
il
## ]. Letα
fg
l
## := [[α
fg
l
## ]
## 1
## ;...; [α
fg
l
## ]
## K
l
]be the
coefficients of aK
l
-tap linear filter which is used to process
theg-th feature ofl−1-th layer to produce featurev
fg
il
with
convolution. This can be explicitly written as
## [v
fg
il
## ]
n
## = [α
fg
l
## ∗y
g
i(l−1)
## ]
n
## =
## K
l
## ∑
k=1
## [α
fg
l
## ]
k
## [y
g
i(l−1)
## ]
n−k
## .(14)
Thel-th layer therefore producesF
l−1
## ×F
l
featuresv
fg
il
with
the  same  size  as  the  input.  By  aggregating  all  features  and
passing through a pointwise nonlinearity functionσ, thel-th
Algorithm  1Resource Allocation at Nodei
1:fort∈Zdo
2:ifNodeiis active,i∈A(t)then
3:Observe node statex
i
(t)and sety
## (0)
i
## (t) =x
i
## (t).
4:Nodeitransmits  sequence{y
## (k)
i
## (t−1)}
## K−2
k=0
to
transmitterj∈N
i
## (t).
5:Nodeiforms aggregation sequencey
i
(t)based on
information from its active neighbors.
## 6:
Nodeiupdates resource levelp
i
(t) =φ(H
i
(t),A) =
y
iL
## (t).
## 7:else
## 8:
Nodeireceives information from its active neighbors
and forms aggregation sequencey
i
## (t).
9:Nodeikeeps resource levelp
i
## (t) =p
i
## (t−1).
10:end if
11:end for
layer final output is
y
il
## =σ
l
## [v
f
il
## ] =σ
l
## 
## 
## F
l−1
## ∑
g=1
v
fg
il
## 
## 
## =σ
l
## 
## 
## F
l−1
## ∑
g=1
α
fg
l
## ∗y
g
i(l−1)
## 
## 
## .
## (15)
At the first layer, we can rewrite the output features from input
on nodeito show the involvement of graph structure as
## [y
fg
i1
## ]
n
## =
σ
## 1
## [
## K
## 1
## ∑
k=1
## [α
fg
## 1
## ]
k
## [
n−k−1
## ∏
m=0
## ̃
## H(t−m)x(t−n+k)
## ]
i
## ]
## .(16)
The filter parameters are shared across all the nodes. Grouping
all the parameters, we can get a filter tensor asA={α
fg
l
## }
l,f,g
## .
Therefore, the operator can be defined as
φ(H
i
(t),A) =y
iL
## (t).(17)
The output can be seen as the decentralized resource allocation
action at nodeiat timet. Functionφhere is shared across all
the nodes with the same filter tensorA, which means we train
a common GNN for all nodes other than a node-wise allocation
function. Each node input its own local information sequence
and get their corresponding resource allocation strategy. This
generality also leads to the transferability of our trained GNN,
which will be discussed in the following section. The detailed
operation of this resource allocation process for each node is
given in Algorithm 1. During the training phase, Algorithm 1
is implemented at each node to give performance feedbacks
when updating parameters in Agg-GNN.
Remark  2Observe  that  the  formation  of  the  aggregation
sequence in Algorithm 1 requires nodes exchange both channel
state informationh
ij
(t)and node state informationx
i
## (t)with
neighboring devices a total ofKtimes. We emphasize that,
while a total ofKexchanges are performed, only one exchange
is  needed  per  time  instancet,  thus  rendering  no  additional
overhead relative to decentralized methods with only single-
hop neighborhood exchanges [31]. Moreover, the number of
exchanges can be controlled via the channel thresholdη
## 0
that

## 6
i
j
## 1
j
## 2
j
## 3
j
## 4
k
## 1
k
## 2
i
j
## 1
j
## 2
j
## 3
j
## 4
h
ij
## 1
## (t)x
j
## 1
## (t−1)
h
ij
## 2
## (t)x
j
## 2
## (t−1)
h
ij
## 3
## (t)x
j
## 3
## (t−1)
i
j
## 1
j
## 2
j
## 3
j
## 4
k
## 1
k
## 2
h
j
## 3
k
## 1
## (t−1)x
k
## 1
## (t−2)
h
j
## 3
k
## 2
## (t−1)x
k
## 2
## (t−2)
Fig. 2: An example network at timetis shown with gray nodes inactive and blue nodes active (left). Nodeicollects information
from 1-hop neighbors (middle) and 2-hop neighbors (right). At timet, the neighbors of nodei, which are close enough toi
and also active, send directly their delayed node information{x
j
## 1
## (t−1),x
j
## 2
## (t−1),x
j
## 3
(t−1)}to nodeiwhich formy
## (1)
i
## (t).
The signaly
## (1)
j
## 3
(t−1)sent from nodej
## 3
to nodeiis actually formed by delayed information{x
k
## 1
## (t−2),x
k
## 2
## (t−2)}from
nodei’s 2-hop neighborsk
## 1
andk
## 2
, which may be inactive at timet.
sets the sparsity of the graph.
## IV.  PERMUTATIONEQUIVARIANCE
The Agg-GNN architecture detailed in(14)-(17)is advan-
tageous  for  decentralized  resource  allocation  not  only  in  its
distributed inference capabilities, but perhaps just as critically
in its adherence to an essential property of wireless networks.
In particular, general GNN architectures are known to maintain
anequivariance to permutationsof the underlying graph [41].
This property is indeed critical for autonomous decision making
policies in wireless networks, which are inherently dynamic in
their underlying topology. Given that learning is typically done
in a fixed environment or network, a notion oftransference
is needed for practical implementation in which the learned
policy must maintain strong performance even as the network
reconfigures over time.
In  this  section,  we  verify  the  permutation  equivariance
property of the Agg-GNN architecture with both synchronous
and asynchronous aggregation sequences. Moreover, we demon-
strate  the  same  permutation  equivariance  property  for  the
general decentralized resource allocation problem in(4)and
establish an optimality of an Agg-GNN policy across permuta-
tions of the wireless network, thus facilitating transference of
the proposed resource allocation policy across varying network
topologies of similar density.
To study the permutation equivariance in wireless networks,
recall that the graphHtogether with input signalxare drawn
randomly  from  a  joint  distributionm(H,x)and  the  output
is  written  as(17).  Consider  that  as  the  underlying  network
changes in topology, the joint stochastic process distribution
is  then  given  by  a  transformed  distributionˆm(
## ˆ
## H,
## ˆ
x)of  the
stochastic  process{
## ˆ
## H(t),
## ˆ
x(t)}
t∈Z
,  which  is  also  assumed
stationary. With a similar way to(2), the history information
## ˆ
Hcan be formulated as
## ˆ
## H
i
## (t) :=
## K−1
## ⋃
k=0
## {
## [
## ˆ
## H(t−k+ 1)]
jj
## ′
## ,[
## ˆ
x(t−k)]
j
## ′
## |(18)
j∈
## ˆ
## N
k−1
i
## (t),j
## ′
## ∈
## ˆ
## N
k
i
## (t)
## }
## ,
where the neighboring set can be defined similarly as
## ˆ
## N
i
## (t) =
## {[
## ˆ
## H(t)]
ij
## ≥η
## 0
## ,j∈ A(t)}
and
## ˆ
## N
k
i
## (t) :={j
## ′
## ∈
## ˆ
## N
j
## (t−k+
## 1),j∈
## ˆ
## N
k−1
i
(t)∩A(t)}.
For wireless network transformations we focus on the case
of  network  permutations.  In  particular,  we  define  a  set  of
permutation  matrices  of  dimensionmas  the  set  of  binary
matrices defined as
ψ={Π∈{0,1}
m×m
## :Π1=1,Π
## T
## 1=1}.(19)
Applying a permutation matrixΠ∈ψto a signalxasΠ
## T
x
indicates a reordering of elements in the vector. Likewise an
application to matrixHasΠ
## T
HΠindicates a corresponding
reordering  of  columns  and  rows.  In  the  setting  of  wireless
networks, this can be interpreted as the permutation of locations
or labels of the transmitters and paired receivers.
As  in  Section  II  we  import  a  function  setΦ(H,A)with
lower dimensional parameters. We first prove that the outputs
of the same filter tensor is permutation equivariant, which can
be stated as follows.
## Proposition  1
Consider graphsHand
## ˆ
Htogether with signals
xand
## ˆ
x,  we  have
## ˆ
## H=Π
## T
HΠand
## ˆ
x=Π
## T
xfor  some
permutation  matrixΠ.  The  sparsifying  matrixQis  also
permuted accordingly, which can be written as
## ˆ
## Q=Π
## T
## QΠ.
The output of the Agg-GNN with filterAto the pairs(H,x)
and(
## ˆ
## H,
## ˆ
x)are such that:
## Φ(
## ˆ
## H,A) =Π
## T
## Φ(H,A).(20)
This proposition states the inherent permutation equarvari-
ance property of the Agg-GNN due to the equivariant manner
in which the aggregation sequence is formed and the resulting
convolution structure. These results imply that an appropriately
permuted output is obtained from a permuted input.
This permutation equivariance is not only a valuable structure
for the parametrization to hold, but is moreover a fundamental
property  of  the  wireless  resource  allocation  problem  itself.
We  may  then  study  the  effect  that  a  permutation  brings  to
the  optimal  resource  allocation  problem.  In  order  to  do  so,
we first state the following assumptions thatu
## 0
andu(r)are

## 7
permutation invariant whilefis permutation equivariant, which
can be written explicitly as follows.
Assumption  1The utility functionu
## 0
and constraint function
u(r)are  permutation  invariant,  while  reward  functionfis
permutation equivariant, i.e.∀Π∈ψ,
u
## 0
## (Π
## T
r) =u
## 0
## (r)(21)
u(r)≥0↔u(Π
## T
r)≥0(22)
f(
## ˆ
## P,
## ˆ
## H,
## ˆ
x) =Π
## T
f(P,H,x),(23)
where
## ˆ
## H=Π
## T
## HΠ
and
## ˆ
x=Π
## T
xare  channel  state  and
node  state  permutations  respectively,  while
## ˆ
## P=Π
## T
## P
is  a
resource allocation permutation.
The above assumption means that if the nodes in the network
are  reordered,  the  utility  function  stays  the  same  and  the
constraint  functions  are  all  satisfied  as  well.  This  can  be
realized by carefully designingu
## 0
andu, but still holds for
many  common  cases  of  utilities  and  constraints.  Moreover,
the reward function is reordered accordingly to the permuted
nodes—a  property  held  for  common  reward  functions,  e.g.,
link capacity. We note that the examples given in SectionII-A
all satisfy this assumption.
Under this assumption, we may establish that the optimal,
unparameterized, resource allocation strategy of problem(4)
is  also  permutation  equivariant.  We  state  this  result  in  the
following proposition from [19].
Proposition  2Consider the wireless resource allocation prob-
lem in(4)for a wireless network given by the state distribution
m(H,x),  where  respective  functions  satisfy  Assumption  1.
Further consider a wireless network permuted by some matrix
Π∈ψ,  given  by  the  probability  distributionˆm(
## ˆ
## H,
## ˆ
x)of
the stochastic process{
## ˆ
## H(t),
## ˆ
x(t)}
t∈Z
, where
## ˆ
## H=Π
## T
## HΠ,
## ˆ
x=Π
## T
x, and
## ˆm(
## ˆ
## H,
## ˆ
x) = ˆm(Π
## T
## HΠ,Π
## T
x) =m(H,x).(24)
Further assume there exists a policy that is equivariant toΠ,
i.e.
## ˆ
## P(
## ˆ
## H) =Π
## T
## P(H).(25)
Then, the optimal resource allocation policyP
## ∗
(H)is permu-
tation equivariant, and thus satisfies:
u
## 0
## (
## ˆ
r) =u
## 0
## (r),u(
## ˆ
r)≥0↔u(r)≥0.(26)
## P
## ∗
## (
## ˆ
## H) =Π
## T
## P
## ∗
## (H).(27)
From the above proposition, we can see that the resource
allocation  strategy  follows  the  permutation  of  nodes  in  the
network, which is consistent with the intuition of how resource
allocation should adapt to structural changes in the network.
With  the  propositions  brought  out  above,  we  can  state  the
theorem from [19] as follows.
## Theorem  1
Consider the wireless resource allocation problem
in(5)for  a  wireless  network  given  by  the  state  distribution
m(H,x), where respective functions satisfy Assumption 1 and
the  parametrization  is  given  by  an  Agg-GNN  as  defined  in
(17). Further consider a wireless network permuted by some
matrixΠ∈ψ, given by a state distributionˆm(
## ˆ
## H,
## ˆ
x), where
## ˆ
## H=Π
## T
## HΠ,
## ˆ
x=Π
## T
x, and
## ˆm(
## ˆ
## H,
## ˆ
x) = ˆm(Π
## T
## HΠ,Π
## T
x) =m(H,x).(28)
Then,  the  solutions  for(5)A
## ∗
and
## ˆ
## A
## ∗
underˆm(
## ˆ
## H,
## ˆ
x)and
m(H,x)respectively satisfy
## ˆ
## A
## ∗
## =A
## ∗
## .(29)
Theorem 1 states that if two networks are permutations of
each other, they have the same optimal Agg-GNNs. Thus, an
Agg-GNN trained on a network with state distributionm(H,x)
can  be  transferred  to  one  with  state  distributionˆm(
## ˆ
## H,
## ˆ
x)
without  loss  of  optimality.  While  the  graph
## ˆ
Hand  signal
## ˆ
xthat compose the history information set
## ˆ
Hare different as
they follow another distribution, the implemented filter tensor
Akeeps the same. We call thistransferabilityof the trained
Agg-GNN. It is important to state this theorem as large scale
networks can be seen as permutations of each other. This notion
of transference is further explored numerically in Section VI.
## V.  PRIMAL-DUALTRAINING
The  optimal  Agg-GNN  for  allocating  resources  in  the
wireless network is specified by the optimal filter tensorA
## ∗
given in(5). To solve the constrained optimization problem, we
convert the constrained form in(5)to the so-called Lagrangian
function, i.e.,
L(A,r,λ,μ) =u
## 0
## (r)+
λ
## T
[E[f(Φ(H,A),H,x)]−r] +μ
## T
u(r),(30)
whereλ,μ≥0are introduced as the dual variables that penal-
ize constraint violation in(30). The resulting dual optimization
problem of(5)consists of maximizing and minimizingLwith
respect to the primal and dual variables, respectively, i.e.,
## [
## ˆ
## A
## ∗
## ,
## ˆ
r
## ∗
## ,λ
## ∗
## ,μ
## ∗
] = min
λ,μ≥0
max
## A,r
L(A,r,λ,μ).(31)
Observe in(31)that the optimal filter tensor of the dual problem
## ˆ
## A
## ∗
and associated expected rewards
## ˆ
r
## ∗
are found as the saddle
point  of  the  Lagrangian  function  with  dual  variablesλand
μ.  For  sufficiently  dense  parametrizations  it  can  be  shown
that dual-optimal filter tensor is close to that of the original
constrained problem in (5) [16].
The primal-dual method often employed is to alternatively
update  primal  and  dual  variables  with  gradient  ascent  and
descent respectively. Letτdenote an iteration index and >0
as the step-size. Due to the asynchronous activation patterns
of nodes, inactive nodes cannot utilize the current parameter
tensorA(τ). The centralized learner keeps and updatesA(τ),
while we further define the local copy at nodeiasA
i
## (τ). We
store all the local copies together asA(τ) :={A
i
## (τ)}
m
i=1
## . The
local copies are expressed are:
## A
i
## (τ) :=
## {
A(τ)ifi∈A(τ),
## A
i
(τ−1)ifi /∈A(τ).
## (32)

## 8
The primal updates are obtained by gradient ascent updates
on the Lagrangian function,
r(τ+ 1) =r(τ) +[∇
r
u
## 0
## (r(τ)) +∇
r
u(r(τ))μ(τ)−λ(τ)],
## (33)
A(τ+ 1) =A(τ) +[∇
## A
E[f(Φ(H,A),H,x)]]λ(τ).
## (34)
Likewise,  the  dual  variables  are  updated  by  performing
gradient descent iterations on the Lagrangian function,
μ(τ+ 1) = [μ(τ)−u(r(τ))]
## +
## ,(35)
λ(τ+ 1) =λ(τ)−[E[f(Φ(H,A),H,x)]−r(τ)].(36)
As  we  can  notice,(34)and(36)cannot  be  computed
without explicit knowledge of distributionm(H,x). This can be
resolved by using stochastic updates by sampling a realization
(H(τ),x(τ))and update according to:
A(τ+ 1) =A(τ)+
## [∇
## A
f(Φ(H(τ),A(τ)),H(τ),x(τ))]λ(τ),(37)
λ(τ+ 1) =λ(τ)−[f(Φ(H(τ),A(τ)),H(τ),x(τ))−r(τ)].
## (38)
To   implement(38),   we   can   use   the   observed   outcome
f(Φ(H(τ),A(τ)),H(τ),x(τ))directly  without  the  need  to
know the explicit model of functionf. However, for(37)we
need  the  gradient  offwhich  cannot  be  observed  from  the
system. We mimic the randomized policies employed in policy
gradient methods [44] and seeΦ(H,A)as a random variable
with probability distributionΨ(H,A). The gradient therefore
can be rewritten as
## ∇
## A
## E
## Φ
[f(Φ(H,A),H,x)] =
## E
## Φ
## [
f(Φ(H,A),H,x)∇
## A
logΨ(H,A)
## T
## ]
## .(39)
The unknown gradient offis replaced with the expectation
of  the  gradient  ofΨ,  which  can  be  set  by  assuming  a
common distributionΨ(H,A). With this gradient estimation
implemented,Acan be updated as
A(τ+ 1) =A(τ)+[f(Φ(H(τ),A(τ)),H(τ),x(τ))
## ∇
## A
logΨ(H(τ),A(τ))
## T
λ(τ)].(40)
The detailed algorithm for the primal-dual training of the
Agg-GNN  is  shown  in  Algorithm  2.  In  Step  2,  each  node
generates its own local sequence following Algorithm 1. To-
gether with current states, each node can compute the allocation
strategy and probe the systemf(Φ(H(τ),A(τ)),H(τ),x(τ)).
In Step 4, the primal-dual gradient updates are performed. The
process is repeated until convergence.
## Remark  3
We  note  here  that  the  training  of  the  allocation
function is done jointly at all nodes, which means that only
the data known by all the nodes are used to train the network.
All  the  nodes  are  working  collaboratively  to  maximize  the
same  global  objective  and  in  the  mean  time  sharing  the
network parameters. The execution of the allocation strategy is
decentralized at each node in the meanwhile. This framework
is often employed in many existing works due to its benefits
for resource cost and stability. The decision of each node is
still different due to different aggregation input sequence on
each node.
Remark  4We stress that the time index used in the primal-
dual  training  processτdoes  not  need  to  be  the  same  as
the execution time indext. That is, the training process can
be  performed  offline  using  any  sequence  of  state  samples
from previous experience or previously collected and stored
information. We use the separate indicesτandtto emphasize
this difference in time.
Algorithm  2Primal-Dual Training Method
1:forτ∈Zdo
## 2:
Transmitters generate aggregation sequence and decide
their  resource  levelsΦ(H(τ),A(τ))w.  Alg.  1  based
on current channel states and parameter set.
3:Observe rate feedbackf(Φ(H(τ),A(τ)),H(τ),x(τ))
4:Update primal and dual variables as (33)-(36)
r(τ) +[∇
r
u
## 0
## (r(τ)) +∇
r
u(r(τ))μ(τ)−λ(τ)],
## [μ(τ)−u(r(τ))]
## +
## ,
λ(τ)−[f(Φ(H(τ),A(τ)),H(τ),x(τ))−r(τ)],
A(τ) +[f(Φ(H(τ),A(τ)),H(τ),x(τ))
## ∇
## A
logΨ(H(τ),A(τ))
## T
λ(τ)]
5:end for
## VI.  NUMERICALEXPERIMENTS
In  this  section,  we  provide  a  numerical  study  of  the
performance  of  the  proposed  Agg-GNN  parametrization  for
decentralized  power  control  problem  amongmtransmitters
over  an  AWGN  channel  with  interference  as  presented  in
SectionII-A1. With utility function set as the sum-rate capacity,
constraint  function  can  be  set  as  the  maximum  total  power
budgetP
max
. The complete problem can be formulated as
r
## ∗
= max
p
m
## ∑
i=1
r
i
## (41)
s.t.r=E
## 
## 
## 
log
## 
## 
## 
## 1 +
## |h
ii
## (t)|
## 2
p
i
## (H
i
## (t))
## 1 +
## ∑
j∈N
it
## |h
ij
## (t)|
## 2
p
j
## (H
j
## (t))
## 
## 
## 
## 
## 
## 
## ,
## E[1
## T
p]≤P
max
,  p
i
## (H
i
## (t))∈{0,p
## 0
## }.
The  Agg-GNN  is  trained  in  a  model-free  manner  using  the
primal-dual policy gradient method presented in Algorithm 2
in a variety of representative wireless network scenarios. In all
cases, we verify its performance by comparing against a set
of both model-based and model-free baseline power allocation
methods.
A.  Synchronous setting
We begin by studying the wireless ad-hoc networks where
each  transmitter  has  a  unique  receiver,  i.e.m=n,  and

## 9
assume that nodes operate on synchronous clocks, i.e.A(t)≡
## {1,...,m}
.  To  construct  this  network,  we  first  dropm
transmitters  randomly  uniformly  within  the  range  ofa
i
## ∈
## [−m,m]
## 2
,i= 1,2...,m.  Each  paired  receiver  is  located
randomly  withinb
i
## ∈[a
i
## −m/4,a
i
## +m/4]
## 2
.  The  fading
channel state is composed of a large-scale pathloss gain and a
random fast fading gain, which can be written ash
ij
## =h
l
ij
h
f
ij
## ,
h
l
ij
## =‖a
i
## −b
j
## ‖
## −2.2
, the real and imaginary part at initial time
ish
fr
ij
## (0),h
fi
ij
(0)∼N(0,1)as(6)indicates. The relativity of
channel coefficients is measured byδwhich is set as0.3in
this scenario.
By  employing  the  algorithm  we  present  in  Algorithm  2,
we train an Agg-GNN withL= 10hidden layers, each with
## F
l
= 1filter  with  lengthK
l
= 10and  a  standard  ReLu
nonlinear activation function, i.e.σ(y) = [y]
## +
. The final layer
normalizes the outputs through a sigmoid function. The number
of total parameters trained therefore is 100 which is invariant
to the size of wireless networks. We compare our algorithm
with three existing heuristic methods for solving the problem
stated in (41):
•WMMSE [31] in a distributed setting with fixed number
of iterations per allocation decision. This is amodel-based
approach that assumes knowledge of the capacity function
in (41),
•Equal power allocation, i.e. assignP
max
/mto all trans-
mitters,
## •
Random full power allocation, i.e. each transmitter trans-
mits with full powerp
## 0
with probabilityP
max
## /(p
## 0
m).
In [31], the information exchange complexity is controlled by
setting a maximum number of iterations in the algorithm. Simi-
larly, in our algorithm Agg-GNN, the complexity of information
exchanges is measured by the maximal neighborhood range. To
compare these two distributed algorithms, we set the number of
iterations and maximal hop size as the same. Finally, we also
compare  with  the  existing  Selection  Graph  Neural  Network
method [19], which we stress is acentralizedimplementation.
The network is set withL= 10hidden layers, each withF
l
## = 1
graph filter of lengthK
l
= 10. The centralized GNN is trained
in the same model-free manner as used for the Agg-GNN.
In Figure 3 we show the performance through the learning
process of the above mentioned algorithms under a medium
scale network system withm= 25transmitter-receiver pairs. It
can be seen that Agg-GNN outperforms all decentralized meth-
ods while almost matching the performance of the centralized
Sel-GNN  method. The  primal-dual  training process  of  Agg-
GNN converges slower than that of Sel-GNN due to limited
local  information.  While  the  Agg-GNN  performance  gain
over WMMSE is small, the performance gain is nonetheless
achieved  in  a  model-free  manner.  In  Figure  4  we  show  the
same comparison with a larger network setting withm= 50
pairs. Here, the Agg-GNN matches the performance of the Sel-
GNN and significantly outperforms all decentralized baseline
methods. These results suggest a greater opportunity for gain
over  existing  heuristics  in  larger  network  scenarios.  To  be
sure of constraints satisfaction, we further check the constraint
violation  during  the  primal-dual  training  process  for  these
two scenarios of Agg-GNN. The result is shown in Figure 5,
demonstrating proper satisfaction in both network scenarios.
## 0500010000    15000    20000    25000    30000    35000    40000
## 0
## 0.5
## 1
## 1.5
## 2
## 2.5
## 3
## 3.5
## 4
## 4.5
Fig. 3: Performance comparison during training for 25 nodes
with 5 hops.
## 0500010000150002000025000300003500040000
## 0
## 0.5
## 1
## 1.5
## 2
## 2.5
## 3
## 3.5
Fig. 4: Performance comparison during training for 50 nodes
with 6 hops.
Next, we study the performance of Agg-GNN with differ-
ent  values  of  maximal  neighborhood  range  under  different
coherence time settings. Figure 6 shows the final performance
of  Agg-GNN  with  respect  to  the  length  of  aggregation,  i.e.
K. We can see that the performance would converge after a
certain aggregation length, which indicates only finite number
of  information  exchanges  are  needed  for  a  large  network.
This value tends to indicate the diameter of the network. The
coherence  time  can  be  reflected  byδin  the  channel  model
(6). Asδgets smaller, the correlation between each time step
becomes stronger. Aggregation information of the same length
therefore helps more to make current decision. As is shown in
Figure 6, the performance increases asδgets smaller and there
is greater correlation in delayed channel state information—see
Remark 1. The relative sum of capacity indicates the ratio of the
sum of capacity achieved by Agg-GNN to that of WMMSE so
as to normalize the difference caused by the change of channel
distributions.

## 10
## 0500010000150002000025000300003500040000
## -50
## -40
## -30
## -20
## -10
## 0
## 10
## 20
## 30
## 40
## 50
Fig. 5: Constraint violation of Agg-GNN during the learning
process for 25 nodes and 50 nodes ad-hoc networks.
## 23456789
## 0.95
## 1
## 1.05
## 1.1
## 1.15
## 1.2
## 1.25
Fig. 6: Performance comparison of different hop sizes for 25
nodes ad-hoc networks.
B.  Asynchronous setting
We  next  evaluate  the  performance  of  the  Agg-GNN  and
primal-dual learning method for decentralized resource alloca-
tion under the asynchronous setting. We model this asynchrony
of  working  and  sleeping  patterns  of  different  transmitters
by  considering  a  collection  ofN
act
active  subsets  denoted
as{A
i
## }
## N
act
i=1
,  whereA
i
⊆ {1,2,...,m}for  alli.  In  our
simulations such subsets are generated randomly. At each time
t, we randomly draw a set of active nodesA(t)∈{A
i
## }
## N
act
i=1
## .
Under the asynchronous setting, we demonstrate the perfor-
mance of the Agg-GNN relative to baseline methods during
the  primal-dual  training  process  in  Figure  7  for  50  nodes
setting. We set the number of active nodes at each time step
to be a Poisson distributed random variable withλ= 25. To
be consistent with the comparison, here the Equal, Random
and WMMSE algorithms are set to update resource allocation
actions  everym/λ= 2time  slots.  Observe  that,  while  the
performance degrades relative to the synchronous setting, the
## 0500010000    15000    20000    25000    30000    35000    40000
## 0
## 0.5
## 1
## 1.5
## 2
## 2.5
## 3
Fig.  7:  Performance  comparison  for  50  nodes  in  an  asyn-
chronous setting.
Agg-GNN  still  either  meets  or  exceeds  the  performance  of
the  non-GNN  baseline  methods.  It  can  further  be  observed
that,  due  to  the  additional  noise  in  random  wake  patterns,
there  is  greater  oscillation  in  the  convergence  curves  in  the
asynchronous setting.
## C.  Transference
In this section we study the transference of the learned graph
neural network by training the Agg-GNN in a fixed wireless
network  and  observing  the  performance  on  new  randomly
drawn networks of the same or increasing size. As we have
presented in Theorem 1, an Agg-GNN remains optimal across
permutations of a wireless network. Thus, we may expect that
an Agg-GNN trained to exhibit strong performance on a single
network should exhibit strong performance on new networks,
given that they are close to the original network up to some
permutations. Here we investigate the transference capabilities
on the randomly drawn networks with equal size and density as
shown in Figure 8 and Figure 9 for networks of sizem= 25
andm= 50respectively. The histograms show the empirical
distribution of sum-of-rate achieved under randomly generated
networks. We can see from the results that the learned Agg-
GNN performs well on another network, as suggested by the
permutation equivariance of the policy.
Another form of transference that is critical for the imple-
mentation of learning models in large scale wireless networks
is  a  transferenceacross  scale,  by  which  the  performance
of  an  Agg-GNN  is  evaluated  in  new  networks  with  fixed
density but varying increasing size. In other words, we train
a  neural  network  on  a  network  withmnodes  and  evaluate
on  a  network  withm
## ′
nodes.  Recall  that  the  Agg-GNN  is
fully specified by the filter tensorA, which acts directly on
the aggregation sequence and can therefore be implemented
directly  on  networks  (i.e.  graphs)  of  any  size.  To  keep  the
network density fixed, we drop the transmitters randomly at
a
i
## ∈[−
## √
mm
## ′
## ,
## √
mm
## ′
## ]
## 2
and  its  correspondent  receiver  at
b
i
## ∈[a
i
## −m/4,a
i
## +m/4]
## 2
. We explore the performance of
the  learned  Agg-GNN  in  networks  of  increasing  size.  Agg-
GNNs are trained on networks of sizem= 25andm= 50
respectively,  and  the  performances  are  shown  in  Figure  10

## 11
Fig.  8:  Performance  comparison  in  other  randomly  drawn
networks of equal size withm= 25.
Fig.  9:  Performance  comparison  in  other  randomly  drawn
networks of equal size withm= 50.
and Figure 11 in randomly drawn networks of increasingm
## ′
relative to heuristic baselines. It can be observed that even with
the network size increasing, the original Agg-GNN with a fixed
number of trained parameters continues to outperform other
heuristic  methods.  This  indicates  that  Agg-GNNs  are  more
efficient  in  parameter  size  than  traditional  neural  networks
due to the structural properties imposed in the architecture as
we have discussed in Section II. The demonstrated capability
of  transferring  across  scale  suggests  that,  while  fully  large
scale  wireless  networks  may  be  difficult  to  access  during
the  training  process,  it  is  sufficient  to  train  an  Agg-GNN
on  a  representative  smaller  network  given  their  permutation
equivariance and stability properties.
D.  Multi-cell interference network
Lastly, we consider the cellular network scenario wheren
base stations servemcellular users which are distributed evenly
## 50100150200250300
## 2
## 2.5
## 3
## 3.5
## 4
## 4.5
Fig.  10:  Performance  comparison  in  larger  randomly  drawn
networks of equal density withm= 25.
## 50100150200250300
## 1.6
## 1.8
## 2
## 2.2
## 2.4
## 2.6
## 2.8
## 3
## 3.2
## 3.4
Fig.  11:  Performance  comparison  in  larger  randomly  drawn
networks of equal density withm= 50.
around the correspondent base station. In Figure 12, we show
the performance of Agg-GNN compared with other methods
during the training process on a network ofn= 5cells and
m= 50users.  We  can  see  that  Agg-GNN  still  outperforms
other methods in this large and practical network setting. In
Figure 13, performance are compared with different values of
maximal neighborhood range. We can see that the performance
also  converges  after  a  certain  length.  With  more  channels
involved  in  this  cellular  setting,  the  minimum  number  of
information exchanges is also larger compared to the previous
adhoc setting.
## VII.  CONCLUSION
We consider the problem of decentralized resource alloca-
tions  in  wireless  networks.  By  parameterizing  the  resource
allocation  function,  we  can  train  a  graph  neural  network
with primal-dual model-free learning method. Each node can
get locally aggregated information from its active neighbors

## 12
## 0500010000150002000025000300003500040000
## 0
## 0.5
## 1
## 1.5
## 2
## 2.5
## 3
## 3.5
Fig. 12: Performance comparison during training for 5 BS and
50 Users. (Hop size=8).
## 56789    10   11   12   13   14   15   16
## 2.85
## 2.9
## 2.95
## 3
## 3.05
Fig. 13: Performance comparison of different hop sizes for 50
users in cellular setting.
with some delay, which incorporates the underlying network
structure  of  the  system.  We  consider  both  synchronous  and
asynchronous settings by involving heterogeneous working pat-
terns for each node. We propose a policy based on Aggregation
Graph Neural Networks, whose dimension does not scale with
network size and can be implemented over the air. We further
prove  the  algorithm  preserves  the  permutation  equivariance
with  respect  to  the  network  structure.  We  verify  our  results
with  a  series  of  numerical  simulation  results  demonstrating
strong performance and transference.
## APPENDIXA
## PROOF OFPROPOSITION1
Proof.We first begin with the simple version omitting the
time  stamps  and  a  constantHmatrix.  We  look  at  the  layer
l= 1and  take  the  input
## ˆ
y
i0
## = [[
## ˆ
x]
i
## ,[
## ˆ
## H
## ˆ
x]
i
## ,...,[
## ˆ
## H
## K−1
## ˆ
x]
i
## ].
At nodei, the output of the first layer is given by:
## ˆ
y
i1
## =σ
## 1
## [α
## 1
## ∗
## ˆ
y
i0
## ]
## =σ
## 1
## [α
## 1
## ∗[[
## ˆ
x]
i
## ; [
## ˆ
## H
## ˆ
x]
i
## ;...[
## ˆ
## H
## K−1
## ˆ
x]
i
## ]].
First we realize that for a generalk, we have:
## ˆ
## H
k
## =Π
## T
## HΠΠ
## T
## HΠ...Π
## T
## HΠ=Π
## T
## H
k
## Π,
due to the fact thatΠΠ
## T
=I. By inserting the definition of
## ˆ
x, we can get
## ˆ
y
i1
## =σ
## 1
## [α
## 1
## ∗[[Π
## T
x]
i
## ; [Π
## T
## Hx]
i
## ;...[Π
## T
## H
## K−1
x]
i
## ]]
## =σ
## 1
## [α
## 1
## ∗[Π
## T
## Y]
i
## ] =σ
## 1
## [[α
## 1
## ∗(Π
## T
## Y)]
i
## ],
whereY(t)stands for a matrix representation of the sequences
of signals:
## Y(t) := [y
## (0)
## (t),y
## (1)
## (t),...,y
## (K−1)
## (t)].(42)
As the convolution and matrix permutation are linear operations,
we can get:
## ˆ
y
i1
## =σ
## 1
## [[Π
## T
## (α
## 1
## ∗Y)]
i
## ] =σ
## 1
## [Π
## T
## [α
## 1
## ∗Y]
i
## ]
## =Π
## T
σ
## 1
## [α
## 1
## ∗y
i0
## ] =Π
## T
y
i1
## ,(43)
wherey
i1
is  the  output  of  the  first  layer  under  unpermuted
inputs.(43)is derived based on the pairwise operationσ. As
we  have  shown  the  output  of  a  single  layer  is  permutation
equivalent to its input, it can be concluded that the output of
layersl= 2,3,...,Lis also permutation equivalent.
Moreover,  the  exponent  of  the  constantHmatrix  can  be
replaced with a product sequence of time varyingH(t)matrix
with the equalities still hold, i.e.
k−1
## ∏
i=1
## ˆ
## H(t−i)
## ˆ
x(t−k) =Π
## T
k−1
## ∏
i=1
## H(t−i)x(t−k).(44)
In  addition,  the  input  history  information  we  consider  is
actually  a  limited  channel  matrix  represented  by(1).  With
## ˆ
## Q=Π
## T
QΠ, it can be derived that:
## ˆ
## H(t)◦
## ˆ
Q(t) =Π
## T
H(t)Π◦Π
## T
Q(t)Π=Π
## T
(H(t)◦Q(t))Π.
## (45)
Based  on  our  previous  setting,H(t)◦Q(t) =
## ̃
H(t)can  be
seen as an equivalent channel matrix and the above derivation
process still holds. This therefore comes to the conclusion that
## Φ(
## ˆ
## H,A) =Π
## T
## Φ(H,A).
## APPENDIXB
## PROOF OFPROPOSITION2
Proof.To  prove(26)holds,  we  need  to  first  prove  that
## ˆ
r=Π
## T
r. To begin with, we have:
## ˆ
r=
## ∫
f
## (
## ˆ
## P(
## ˆ
## H),
## ˆ
## H,
## ˆ
x
## )
dˆm(
## ˆ
## H,
## ˆ
x).(46)
Combining with the assumption that
## ˆ
## P(
## ˆ
## H) =Π
## T
P(H), we
can get
## ˆ
r=
## ∫
f
## (
## Π
## T
## P(H),
## ˆ
## H,
## ˆ
x
## )
dˆm(
## ˆ
## H,
## ˆ
x).(47)

## 13
Implement the change of variables of
## ˆ
## Hand
## ˆ
xto get
## ˆ
r=
## ∫
f
## (
## Π
## T
## P(H),Π
## T
## HΠ,Π
## T
x
## )
dˆm(Π
## T
## HΠ,Π
## T
x).
## (48)
With the assumption that functionfis permutation equivariant,
there  isf
## (
## Π
## T
## P(H),Π
## T
## HΠ,Π
## T
x
## )
## =Π
## T
f(P(H),H,x).
Together with (24), this leads to:
## ˆ
r=
## ∫
## Π
## T
f(P(H),H,x)dm(H,x).(49)
Taking the permutation matrix out of the integration we can
get
## ˆ
r=Π
## T
r.(50)
With permutation invariance assumptions ofu
## 0
## (r)andu(r),
result(26)can be derived directly. Therefore, the permutations
of  the  network  and  its  correspondent  resource  allocation
functions result in rewards with the same utility, which indicates
(27) holds.
## APPENDIXC
## PROOF OFTHEOREM1
Proof.For problem(5), suppose that we have the optimal
solution  for  distributionm(H,x)asA
## ∗
with  the  optimal
strategy and reward denoted asΦ(H,A
## ∗
## )andr
## ∗
respectively.
Permute the network with matrixΠ∈ψ, based on Proposition
1, the parameterized allocation strategy satisfies:
## Φ(
## ˆ
## H,A
## ∗
## ) =Π
## T
## Φ(H,A
## ∗
## ).(51)
Following the derivation from (46) to (50),
## ˆ
r=
## ∫
f
## (
## Φ(
## ˆ
## H,A
## ∗
## ),
## ˆ
## H,
## ˆ
x
## )
dˆm(
## ˆ
## H,
## ˆ
x)(52)
## =Π
## T
r=
## ∫
f(Φ(H,A
## ∗
),H,x)dm(H,x).(53)
With the permutation invariance ofu
## 0
, we haveu(r) =u(
## ˆ
r).
Similarly, we suppose the optimal solution for distribution
## ˆm(
## ˆ
## H,
## ˆ
x)is
## ˆ
## A
## ∗
and we have that:
## Φ(
## ˆ
## H,
## ˆ
## A
## ∗
## ) =Π
## T
## Φ(H,
## ˆ
## A
## ∗
## ).(54)
## ˆ
r
## ∗
## =
## ∫
f
## (
## Φ(
## ˆ
## H,
## ˆ
## A
## ∗
## ),
## ˆ
## H,
## ˆ
x
## )
dˆm(
## ˆ
## H,
## ˆ
x)(55)
## =Π
## T
r=
## ∫
f
## (
## Φ(H,
## ˆ
## A
## ∗
),H,x
## )
dm(H,x).(56)
The utility function here satisfiesu(r) =u(
## ˆ
r
## ∗
## ).
## ˆ
r
## ∗
is optimal
forˆm(
## ˆ
## H,
## ˆ
x)andris feasible, whiler
## ∗
is optimal form(H,x)
andris feasible, we have
u
## 0
## (
## ˆ
r
## ∗
## )≥u
## 0
## (
## ˆ
r) =u
## 0
## (r
## ∗
## ),u
## 0
## (r
## ∗
## )≥u
## 0
## (r) =u(r
## ∗
## ).(57)
Therefore,  the  inequalities  must  be  equalities,  which  means
## A
## ∗
is  optimal  forˆm(
## ˆ
## H,
## ˆ
x)and
## ˆ
## A
## ∗
is  optimal  form(H,x).
This concludes the proof.
## REFERENCES
## [1]
Z. Wang, M. Eisen, and A. Ribeiro, “Decentralized wireless resource
allocation with graph neural networks,” in2020 54th Asilomar Conference
on Signals, Systems, and Computers.    IEEE, 2020, pp. 299–303.
## [2]
——, “Unsupervised learning for asynchronous resource allocation in
ad-hoc wireless networks,” inICASSP 2021-2021 IEEE International
Conference on Acoustics, Speech and Signal Processing (ICASSP).   IEEE,
2021, pp. 8143–8147.
## [3]
A. Ribeiro, “Optimal resource allocation in wireless communication and
networking,”J Wireless Com Network, no. 272, 2012.
[4]J. Zhang and D. Zheng, “A stochastic primal-dual algorithm for joint flow
control and mac design in multi-hop wireless networks,” inInformation
Sciences and Systems, 2006 40th Annual Conference on.    IEEE, 2006,
pp. 339–344.
[5]X. Wang, T. Chen, X. Chen, X. Zhou, and G. B. Giannakis, “Dynamic
resource allocation for smart-grid powered mimo downlink transmissions,”
IEEE Journal on Selected Areas in Communications, vol. 34, no. 12, pp.
## 3354–3365, 2016.
## [6]
A.  Khalili,  S.  Akhlaghi,  H.  Tabassum,  and  D.  W.  K.  Ng,  “Joint  user
association  and  resource  allocation  in  the  uplink  of  heterogeneous
networks,”IEEE  Wireless  Communications  Letters,  vol.  9,  no.  6,  pp.
## 804–808, 2020.
[7]C. S. Chen, K. W. Shum, and C. W. Sung, “Round-robin power control for
the weighted sum rate maximisation of wireless networks over multiple
interfering links,”European Transactions on Telecommunications, vol. 22,
no. 8, pp. 458–470, 2011.
## [8]
## A. K. Sangaiah, A. A. R. Hosseinabadi, M. B. Shareh, S. Y. Bozorgi Rad,
A.  Zolfagharian,  and  N.  Chilamkurti,  “Iot  resource  allocation  and
optimization  based  on  heuristic  algorithm,”Sensors,  vol.  20,  no.  2,
p. 539, 2020.
[9]A.  Liu,  V.  K.  Lau,  and  B.  Kananian,  “Stochastic  successive  convex
approximation for non-convex constrained stochastic optimization,”IEEE
Transactions on Signal Processing, vol. 67, no. 16, pp. 4189–4203, 2019.
[10]Y. K. Tun, A. Ndikumana, S. R. Pandey, Z. Han, and C. S. Hong, “Joint
radio resource allocation and content caching in heterogeneous virtualized
wireless networks,”IEEE Access, vol. 8, pp. 36 764–36 775, 2020.
[11]D. Xu, X. Che, C. Wu, S. Zhang, S. Xu, and S. Cao, “Energy-efficient
subchannel  and  power  allocation  for  hetnets  based  on  convolutional
neural network,”arXiv preprint arXiv:1903.00165, 2019.
## [12]
H.  Sun,  X.  Chen,  Q.  Shi,  M.  Hong,  X.  Fu,  and  N.  D.  Sidiropoulos,
“Learning to optimize: Training deep neural networks for wireless resource
management,”IEEE Transactions on Signal Processing, vol. 66, no. 20,
pp. 5438–5453, 2018.
[13]——, “Learning to optimize: Training deep neural networks for interfer-
ence management,”IEEE Transactions on Signal Processing, vol. 66,
no. 20, pp. 5438–5453, 2018.
[14]Z.  Xu,  Y.  Wang,  J.  Tang,  J.  Wang,  and  M.  C.  Gursoy,  “A  deep
reinforcement  learning  based  framework  for  power-efficient  resource
allocation  in  cloud  rans,”  in2017  IEEE  International  Conference  on
Communications (ICC).    IEEE, 2017, pp. 1–6.
[15]W.  Lee,  M.  Kim,  and  D.-H.  Cho,  “Deep  power  control:  Transmit
power  control  scheme  based  on  convolutional  neural  network,”IEEE
Communications Letters, vol. 22, no. 6, pp. 1276–1279, 2018.
## [16]
M. Eisen, C. Zhang, L. F. Chamon, D. D. Lee, and A. Ribeiro, “Learning
optimal resource allocations in wireless systems,”IEEE Transactions on
Signal Processing, vol. 67, no. 10, pp. 2775–2790, 2019.
[17]W.  Cui,  K.  Shen,  and  W.  Yu,  “Spatial  deep  learning  for  wireless
scheduling,”IEEE Journal on Selected Areas in Communications, vol. 37,
no. 6, pp. 1248–1261, 2019.
[18]M.  Lee,  G.  Yu,  and  G.  Y.  Li,  “Graph  embedding  based  wireless  link
scheduling with few training samples,”arXiv preprint arXiv:1906.02871,
## 2019.
[19]M. Eisen and A. R. Ribeiro, “Optimal wireless resource allocation with
random  edge  graph  neural  networks,”IEEE  Transactions  on  Signal
## Processing, 2020.
[20]N. Naderializadeh, M. Eisen, and A. Ribeiro, “Wireless power control
via counterfactual optimization of graph neural networks,”arXiv preprint
arXiv:2002.07631, 2020.
## [21]
J. Guo and C. Yang, “Structure of deep neural networks with a priori
information  in  wireless  tasks,”  inICC  2020-2020  IEEE  International
Conference on Communications (ICC).    IEEE, 2020, pp. 1–6.
## [22]
Y. Shen, Y. Shi, J. Zhang, and K. B. Letaief, “Graph neural networks for
scalable radio resource management: Architecture design and theoretical
analysis,”arXiv preprint arXiv:2007.07632, 2020.
[23]A. Chowdhury, G. Verma, C. Rao, A. Swami, and S. Segarra, “Unfolding
wmmse using graph neural networks for efficient power allocation,”IEEE
Transactions on Wireless Communications, 2021.
[24]——,  “Efficient  power  allocation  using  graph  neural  networks  and
deep algorithm unfolding,” inICASSP 2021-2021 IEEE International
Conference on Acoustics, Speech and Signal Processing (ICASSP).   IEEE,
2021, pp. 4725–4729.

## 14
## [25]
T. Jiang, H. V. Cheng, and W. Yu, “Learning to reflect and to beamform
for intelligent reflecting surface with implicit channel estimation,”IEEE
Journal on Selected Areas in Communications, 2021.
## [26]
Q. Hu, Y. Cai, Q. Shi, K. Xu, G. Yu, and Z. Ding, “Iterative algorithm
induced deep-unfolding neural networks: Precoding design for multiuser
mimo systems,”IEEE Transactions on Wireless Communications, vol. 20,
no. 2, pp. 1394–1410, 2020.
[27]Q. Hu, Y. Liu, Y. Cai, G. Yu, and Z. Ding, “Joint deep reinforcement
learning  and  unfolding:  Beam  selection  and  precoding  for  mmwave
multiuser mimo with lens arrays,”IEEE Journal on Selected Areas in
## Communications, 2021.
[28]A.  Viterbi,CDMA:  Principles  of  Spread  Spectrum  Communication.
## Pearson, 1995.
[29]A.  Chavez,  A.  Moukas,  and  P.  Maes,  “Challenger:  A  multi-agent
system for distributed resource allocation,” inProceedings of the first
international conference on Autonomous agents, 1997, pp. 323–331.
[30]M.  Belleschi,  G.  Fodor,  and  A.  Abrardo,  “Performance  analysis  of  a
distributed resource allocation scheme for d2d communications,” in2011
ieee globecom workshops (gc wkshps).    IEEE, 2011, pp. 358–362.
[31]Q. Shi, M. Razaviyayn, Z.-Q. Luo, and C. He, “An iteratively weighted
mmse  approach  to  distributed  sum-utility  maximization  for  a  mimo
interfering broadcast channel,”IEEE Transactions on Signal Processing,
vol. 59, no. 9, pp. 4331–4340, 2011.
[32]U. Challita, L. Dong, and W. Saad, “Proactive resource management in lte-
u systems: A deep learning perspective,”arXiv preprint arXiv:1702.07031,
## 2017.
## [33]
X. Li, J. Fang, W. Cheng, H. Duan, Z. Chen, and H. Li, “Intelligent power
control for spectrum sharing in cognitive radios: A deep reinforcement
learning approach,”IEEE access, vol. 6, pp. 25 463–25 473, 2018.
## [34]
O. Naparstek and K. Cohen, “Deep multi-user reinforcement learning for
distributed dynamic spectrum access,”IEEE Transactions on Wireless
Communications, vol. 18, no. 1, pp. 310–323, 2018.
## [35]
J.  Kim,  J.  Park,  J.  Noh,  and  S.  Cho,  “Completely  distributed  power
allocation using deep neural network for device to device communication
underlaying lte,”arXiv preprint arXiv:1802.02736, 2018.
[36]P. de Kerret, D. Gesbert, and M. Filippone, “Team deep neural networks
for interference channels,” in2018 IEEE International Conference on
Communications Workshops (ICC Workshops).    IEEE, 2018, pp. 1–6.
[37]H. Ye, G. Y. Li, and B.-H. F. Juang, “Deep reinforcement learning based
resource  allocation  for  v2v  communications,”IEEE  Transactions  on
Vehicular Technology, vol. 68, no. 4, pp. 3163–3173, 2019.
[38]N. Zhao, Y.-C. Liang, D. Niyato, Y. Pei, M. Wu, and Y. Jiang, “Deep
reinforcement  learning  for  user  association  and  resource  allocation
in  heterogeneous  cellular  networks,”IEEE  Transactions  on  Wireless
Communications, vol. 18, no. 11, pp. 5141–5152, 2019.
[39]Y.  S.  Nasir  and  D.  Guo,  “Multi-agent  deep  reinforcement  learning
for dynamic power allocation in wireless networks,”IEEE Journal on
Selected Areas in Communications, vol. 37, no. 10, pp. 2239–2250, 2019.
[40]N.  Naderializadeh,  J.  Sydir,  M.  Simsek,  and  H.  Nikopour,  “Resource
management in wireless networks via multi-agent deep reinforcement
learning,”arXiv preprint arXiv:2002.06215, 2020.
[41]F.  Gama,  A.  G.  Marques,  G.  Leus,  and  A.  Ribeiro,  “Convolutional
neural  network  architectures  for  signals  supported  on  graphs,”IEEE
Transactions on Signal Processing, vol. 67, no. 4, pp. 1034–1049, 2019.
[42]E. Tolstaya, F. Gama, J. Paulos, G. Pappas, V. Kumar, and A. Ribeiro,
“Learning decentralized controllers for robot swarms with graph neural
networks,” inConference on robot learning.   PMLR, 2020, pp. 671–682.
[43]A. Sandryhaila and J. M. Moura, “Big data analysis with signal processing
on graphs,”IEEE Signal Processing Magazine, vol. 31, no. 5, pp. 80–90,
## 2014.
[44]R. S. Sutton, D. A. McAllester, S. P. Singh, and Y. Mansour, “Policy
gradient methods for reinforcement learning with function approximation,”
inAdvances in neural information processing systems, 2000, pp. 1057–
## 1063.

## 1
## Learning Decentralized Wireless Resource
Allocations with Graph Neural Networks
Zhiyang WangMark EisenAlejandro Ribeiro
Abstract—We consider the broad class of decentralized optimal
resource  allocation  problems  in  wireless  networks,  which  can
be  formulated  as  a  constrained  statistical  learning  problems
with  a  localized  information  structure.  We  develop  the  use  of
Aggregation Graph Neural Networks (Agg-GNNs), which process
a sequence of delayed and potentially asynchronous graph aggre-
gated state information obtained locally at each transmitter from
multi-hop  neighbors.  We  further  utilize  model-free  primal-dual
learning methods to optimize performance subject to constraints
in the presence of delay and asynchrony inherent to decentralized
networks. We demonstrate a permutation equivariance property
of  the  resulting  resource  allocation  policy  that  can  be  shown  to
facilitate  transference  to  dynamic  network  configurations.  The
proposed framework is validated with numerical simulations that
exhibit  superior  performance  to  baseline  strategies.
Index Terms—Resource allocation, decentralized, graph neural
networks,  deep  learning
## I.  INTRODUCTION
Rapid growth of user demand and number of access devices
strains the ability of wireless systems to meet quality of service
requirements.  This  challenge  calls  for  the  use  of  optimal
resource allocation policies that make the best possible use of
available bandwidth and power resources [3]. Optimal policies
are, however, intractable to find in all but the simplest scenarios.
In practice, heuristics that try to approximate optimal policies
are used instead in both convex and non-convex conditions; see,
e.g., [4]–[10]. Recent years have seen increasingly successful
attempts at usinglearnedheuristics where a model is trained
to find good resource allocations. Learned heuristics can often
outperform designed heuristics but they also have some other
advantages.  They  are  computationally  less  costly  [11]–[13].
They  can  learn  from  interactions  with  the  environment  and
are  therefore  not  necessarily  reliant  on  access  to  channel
and  rate  models  [14]–[16].  And,  if  the  parametrization  is
suitably chosen, they can scale to networks with large numbers
of  transceivers  [17]–[27].  In  this  paper  we  explore  a  fourth
potential  advantage  of  learned  heuristics:  The  feasibility  of
distributed implementations.
In distributed resource allocation policies transceivers have
knowledge  of  their  local  radio  environment  only  and  make
local decisions based on this information. Distributed policies
have been recognized as a necessity since the early days of
power  control  [28,  Ch.  6]  given  the  rapid  channel  changes
that  are  characteristics  of  wireless  communications.  In  their
Supported by Intel Science and Technology Center for Wireless Autonomous
Systems  and  ARL  DCIST  CRA  W9111NF-17-2-0181.  Z.  Wang  and  A.
Ribeiro  are  with  the  Department  of  Electrical  and  Systems  Engineering,
University of Pennsylvania, PA, email: {zhiyangw, aribeiro}@seas.upenn.edu.
M. Eisen is with Intel Corporation, Hillsboro, OR, email: mark.eisen@intel.com.
Preliminary results presented in [1], [2].
simplest incarnations, distributed policies map local information
to individual node decisions; see e.g, [29], [30]. In their more
involved versions, distributed policies exchange information
with  neighboring  nodes  and  base  their  decisions  on  an  aug-
mented space that includes their observations and the messages
they receive from neighbors [31].
This  evolution  from  leveraging  purely  local  information
towards leveraging information from neighboring agents can
also  be  seen  in  learned  policies.  The  development  of  data-
driven  policies  that  exploit  local  information  [32]–[36]  has
led  to  the  development  of  data-driven  policies  that  further
incorporate information from nearby agents [37]–[40]. Existing
works on decentralized resource allocation, however, largely
ignore  the  global  structure  of  the  wireless  system  beyond
nodes’ immediate neighbors. They, moreover, do not address
the inevitability of information delay and asynchrony between
devices. These environmental factors motivate a learning ap-
proach that can tolerate delays, operate without synchrony, and
leverage information beyond a node’s immediate neighborhood.
The main contribution of this paper is to develop techniques for
learning decentralized policies with these three characteristics.
Specifically,  we  develop  a  scalable  and  learning-based
approach for solving a broad class of decentralized resource
allocation  problems  in  which  a  global  network  utility  is
optimized subject to system constraints. We leverage the tools
of unsupervised learning to design localized resource policies
that  optimize  performance  and  adhere  to  given  constraints
in  realistic  decentralized  environments  subject  to  delay  in
information  exchanges  and  asynchronous  working  clocks.
In  particular,  we  propose  the  use  of  Aggregation  Graph
Neural Networks (Agg-GNNs) [41], which utilize successive
information  exchanges  between  neighboring  nodes  to  allow
devices to locally accumulate global network state information.
The  multiple  layers  of  processing  delayed  information  after
signal  aggregations  in  Agg-GNNs  allow  the  gathering  of
correlated  spatial  and  temporal  information  of  the  global
wireless network, which is also the main distinction between
general graph neural networks [41] and our Agg-GNN method.
In Agg-GNNs, graph shift operations capture the asynchronous
states of communication links and device nodes of the global
network in a manner that is invariant to permutations of the
network. Because the local policy is common among network
nodes,  the  proposed  architecture  can  be  implemented  in  a
manner that is invariant to network size and thus permitting
a  transference  to  larger  networks.  This  is  indeed  of  critical
importance in learning applications of wireless systems, where
only fixed networks of limited size may be available at the time
of training but systems may change frequently during execution.
arXiv:2107.01489v2  [eess.SP]  29 Mar 2022

## 2
We  note  the  recent  use  of  alternative  graph  neural  network
architectures in approximating distributed resource allocation
policies [22]–[24] in a stricter class of problems, disregarding
potential existence of constraints, delay, and asynchrony. The
architecture of Agg-GNN has been successfully implemented
in other scenarios, e.g. robot swarming contrl [42] while here
we consider a novel problem setting in wireless communication
networks. Different from our previous works [1] [2], we make
an extension to consider a general decentralized, asynchronous
resource allocation scenario and we further consider a more
practical correlated channel model.
The  proposed  Agg-GNN  architecture  contains  important
structural properties that allow for decentralized implementation
and  network  transference,  though  the  filter  weights  must
be  carefully  trained  to  optimize  performance  and  satisfy
constraints.  We  utilize  an  unsupervised,  model-free  method
that can optimize generic resource allocation problems subject
to  the  environmental  limitations  of  decentralized  network
architectures. Our main contributions are as follows:
## •
We  introduce  the  Aggregation  Graph  Neural  Networks
(Agg-GNNs) to parameterize a local decentralized policy
for  general  constrained  resource  allocation  problems.
The  Agg-GNN  successively  aggregates  global  network
information at each node, either through synchronous or
asynchronous communications.
•We establish the permutation equivariance of the optimal
Agg-GNN  resource  allocation  policy,  which  facilitates
transference of the learned Agg-GNN to other networks
of varying size.
•We adapt the primal-dual learning method to operate in the
an asynchronous and model-free manner for training Agg-
GNNs to solve constrained resource allocation problems
without explicit model knowledge.
•We perform  extensive numerical  analysis of  the  perfor-
mance and transference of the Agg-GNN in a classical
power allocation problem, in which we demonstrate that
superior performance of the proposed framework relative
to existing baselines.
The  rest  of  this paper  is  organized as  follows.  In  Section
II,  we  introduce  the  general  problem  formulation  of  decen-
tralized wireless resource allocation problems and address the
problem by parameterizing the policies with statistical learning
techniques.  We  further  give  some  specific  examples  in  this
formulation. In Section III, we propose the formulation of Agg-
GNN method to parameterize the policies. We investigate the
important property of permutation equivariance of Agg-GNN
with respect to the input graph structure in Section IV. Section
V gives the model-free primal-dual training method of Agg-
GNN. Section VI shows results from numerical simulations
that demonstrate the performance of our proposed Agg-GNN
can outperform existing state-of-the-art strategies, as well as
the verification of transference.
## II.  PROBLEMFORMULATION
We  consider  a  cooperative  wireless  system  containingm
transmitters andnreceivers. Each transmitteri∈{1,2,...,m}
is paired with a single receiverr(i)∈{1,2,...,n}. Multiple
transmitters  may  be  paired  with  the  same  receiver—e.g.  a
t=0102030405060
## ...
## T
## 1
Fig. 1: Illustration of multi-level time scale and asynchronous
operating times. The x-axis ticks reflect time instances in which
the  channel  state  changes.  Colored  markers  reflect  the  time
periods  in  which  three  asynchronous  nodes  update  resource
levels and send state information to neighbors. Working clocks
may differ in both periodicity and offset.
cellular uplink—or can be individually paired with a unique
receiver—e.g.  an  ad-hoc  or  device-to-device  network.  Note
that these are two generic network structures that can be used
to define other specific network scenarios. The channel state
at  discrete  time  instancet∈Zis  characterized  by  a  matrix
H(t)∈R
m×m
## +
whose element|h
ij
(t)|:= [H(t)]
ij
stands for
the channel condition between transmitteriand receiverr(j). In
addition to the channel state between a transmitter and receiver,
we additionally consider transmitter, or node, states represented
byx(t)∈R
m
, wherex
i
## (t) := [x(t)]
i
is the application state
of thei-th node at timet, e.g. the current arrival rate of traffic,
queue length, and the state of a control system in operation at
the device. We consider a fast fading environment, in which
both  the  channel  stateH(t)and  node  statex(t)randomly
vary  overt.  We  usem(H,x)to  represent  the  probability
distribution  of  the  joint  stochastic  process{H(t),x(t)}
t∈Z
## .
This distribution is assumed stationary. The fading stateH(t)
may reflect, e.g., shadowing phenomena following a log-normal
distribution, while the node statex(t)may reflect, e.g., packet
arrivals following a Poisson distribution.
In a decentralized network setting, frequent communication
overhead is required to keep all the network nodes operating
under  a  synchronous  clock  without  a  central  controller.  We
design  resource  allocation  policies  for  the  more  general
asynchronous scenarios by modeling heterogeneous working
patterns for each node. The working status of each node varies
relative  to  the  more  granular  reference  time  indext∈Z.
More specifically, we denote the set of active nodes at time
tasA(t)∈ {1,2,...,m}.  This  indicates  that  only  nodes
i∈ A(t)can  take  actions,  such  as  sending  information  to
neighboring nodes, and make decisions, such as updating its
resource allocation strategy. In Figure 1 we show an example
of  this  asynchronous  structure.  The  timeT
i
between  active
time indexes for a nodeireflects the time scale at which it
makes resource allocation decisions.
Technically, the matrixH(t)can be dense as there exists
a  measurable  channel  state  between  all  active  wireless  de-
vices.  However  in  practical  large  network  setting,  unpaired
transmitters and receivers are more likely to be too far from
each other to cause interference, which results in negligible
channel quality between them. We thus consider sparse forms
ofH(t)by  imposing  a  threshold  valueη
## 0
.  Therefore,  for  a
specific nodeiwe focus on the set of active nodes that may
cause  non-negligible  interference  to  its  signal  transmission
and  subsequently  define  the  neighborhood  of  nodeias
## N
i
(t) ={[H(t)]
ij
## ≥η
## 0
,j∈A(t)}. Furthermore, we define a

## 3
sparsifying matrix asQ(t)∈{0,1}
m×m
, with[Q(t)]
ij
## = 1if
j∈N
i
(t)and 0 otherwise. The sparsity ofQ(t)may reflect
the  channel  measurement  bandwidth  of  a  device.  We  then
consider  a  limited  channel  state  matrix
## ̃
H(t)defined  as  the
element-wise product
## ̃
H(t) :=H(t)◦Q(t).(1)
We note that this
## ̃
H(t)incorporates both current channel state
as well as the asynchronous working patterns of neighboring
nodes. Therefore it can represent actual communicating devices
at each time slot.
A receiverr(i)can also receive signals from larger neigh-
borhoods with some delay—e.g. the signal of its neighbors’
neighbors  can  be  received  after  one  additional  time  step.
Recursively, we can then define nodei’sk-hop neighborhood as
## N
k
i
## (t) :={j
## ′
## ∈N
j
(t−k+1),j∈N
k−1
i
(t)∩A(t)}. Based on
this notation, we define locally available observations at nodei
to include states that can either be observed directly or obtained
through delayed information exchanges with neighboring nodes
j∈N
i
(t). Locally available history information collected at
nodeiat timettherefore can be defined as
## H
i
## (t) :=
## K−1
## ⋃
k=0
## {
[H(t−k+ 1)]
jj
## ′
## ,[x(t−k)]
j
## ′
## |(2)
j∈N
k−1
i
## (t),j
## ′
## ∈N
k
i
## (t)
## }
## .
We limit the complexity of information exchanges in(2)by
setting  the  maximal  neighborhood  range  asKand  channel
thresholdη
## 0
, which directly influence the amount of informa-
tion contained inH
i
## (t).
Our   goal   is   to   determine   a   local   resource   allocation
policyp
i
## (H
i
(t))as  a  mapping  of  a  node’s  local  history
information  to  an  instantaneous  resource  allocation  under
some  specific  constraints  for  each  nodei.  When  each  node
is  allocated  with  resource  under  this  mapping  at  timet,
we  can  denote  all  the  decisions  together  asP(H(t)) =
## [p
## 1
## (H
## 1
## (t)),p
## 2
## (H
## 2
## (t)),...,p
m
## (H
m
(t))].  Together  with  sys-
tem  state  pair(H(t),x(t)),  a  collection  of  instantaneous
performance feedbacksf(P(H(t)),H(t),x(t))are observed.
Fast  variations  in  channel  and  node  states  indicates  that  we
need to design with respect to a long term average performance,
which can be evaluated as an expectation with respect to the
channel and node states. Therefore, we definer∈R
m
as the
expected reward under the decision setP(H)over all random
states, i.e.,
r:=E[f(P(H),H,x)]  =
## ∫
f(P(H),H,x)dm(H,x).
## (3)
Here  the  expectation  is  taken  over  both  the  current  random
statesH,xand the history state informationHas determined
by  the  probability  distributionm(H,x)of  the  stochastic
process{H(t),x(t)}
t∈Z
.  Observe  that  since  the  process  is
stationary,  the  expectation  in(3)is  independent  of  the  time
indextand for that reason we have dropped the time index.
The optimal policy is the one that maximizes a global utility
u
## 0
## :R
m
→Rwhile  satisfying  a  set  of  system  constraints
u:R
m
## →R
q
with respect to the long term rewardrin(3).
With all the notations above, the optimal resource allocation
policyP
## ∗
(H)and associated average rewardsr
## ∗
are given by:
## [P
## ∗
(H),r
## ∗
] :=  argmax
P(H),r
u
## 0
## (r)
s.t.r=E[f(P(H),H,x)],
u(r)≥0,P(H)∈P.
## (4)
The joint reward functionfis often non-convex, which makes
the solution of(4)intractable. Heuristic methods are often used
to find local stationary points of(4), e.g. [31], but necessarily
require  explicit  model  knowledge.  In  our  proposed  policy,
we  implement  a  data-driven  method  to  update  the  resource
allocation  strategy  based  on  the  observations  from  previous
policy. With no prior knowledge of the model, we can consider
this as a constrained statistical learning problem. The resource
allocation function for each nodep
i
## (H
i
)can be substituted
with  a  common  functionφ(H
i
,A),  whereφis  a  vector-
valued function family with input a shared parameterA∈R
s
## .
WithΦ(H,A) = [φ(H
## 1
,A),φ(H
## 2
,A),...,φ(H
m
,A)], the
optimization problem (4) therefore can be reformulated as
## [A
## ∗
## ,r
## ∗
] :=  argmax
## A,r
u
## 0
## (r)
s.t.r=E[f(Φ(H,A),H,x)],
u(r)≥0.
## (5)
The benefits of reformulating the problem as(5)is that the
solution set is now a variableAwith controllable dimension
s, instead of dense sets containingHandx. Furthermore, the
function is shared across all the nodes and therefore requires
the  optimization  of  only  a  single  parameterA.  This  avoids
the  need  for  learning  a  separate  policy  for  each  node  and
improves the optimization efficiency as well as permitting a
transferability of the designed policy to new network nodes.
The constraintP(H)∈ Phas been removed for this can be
easily achieved by a projection operation onφ(H
i
,A). It can
be shown, in fact, that selecting an appropriate function family,
such as Fully Connected Neural Networks (FCNNs), with a
large enough parameter dimensionscan make the problems
in(4)and(5)almost the same [36]. However, if we choose to
employ a FCNN, the dimensionsneeded would grow linearly
with  the  wireless  network  size.  Moreover,  traditional  neural
networks  are  not  suited  for  parameterizing  a  policyp
i
## (H
i
## )
for each node whose inputH
i
is of varying dimension—that
is, the amount of neighborhood information collected at each
node varies across nodes and network topologies.
In this paper, we propose to use Aggregation Graph Neural
Networks (Agg-GNNs) over random edge graphs which can
scale well and find good solutions to(5)in larger networks
with limited parameters. The constrained resource allocation
problem  considered  in  this  paper  may  capture  any  type  of
resource, such as power, time slots or frequency bands. Each
of these resource unit structures can be encoded in the neural
network architecture and therefore can be allocated with our
method.  We  proceed  to  present  some  examples  of  practical
resource allocation problems which can be written in the form
of(4)before  we  introduce  the  formulation  of  graph  neural
networks in the following section.

## 4
## Remark  1
It is customary to assume that the state variables
H(t),x(t)are independent and identically distributed (i.i.d.).
We  remove  that  assumption  here  and  allow  for  correlated
channel models. In the numerical experiments of Section VI
we adopt a Rayleigh fading model in whichh
ij
(t)is a complex
normal with zero mean, varianceσ
## 2
, and uncorrelated real and
imaginary parts. The channel’s coherence is described by an
innovation factorδ. Formally, letw
ij
(t)be an i.i.d. sequence
of complex normal random variables with meanE[w
ij
## (t)] = 0
and with real and imaginary parts that satisfyE[Re(w
ij
## (t))
## 2
## ] =
E[Im(w
ij
## (t))
## 2
## ] =σ
## 2
andE[Re(w
ij
(t))Im(w
ij
## (t))] = 0.
Then, the channelh
ij
(t)evolves according to
h
ij
## (t+ 1) =
## √
1−δ h
ij
## (t) +
## √
δ w(t+ 1).(6)
The  innovation  factorδcontrols  the  rate  of  change  of  the
channel  absolute  values|h
ij
(t)|that  form  the  entries  of  the
matrixH(t). Whenδ= 1channel realizations are i.i.d., and
whenδ= 0channel realizations are constant. Since our goal
is to design policies that take advantage of global information
(see Section III), this will play a role in observed performance.
We  expect  smallerδto  lead  to  problems  where  our  learned
policies perform better. Our numerical experiments corroborate
that this is true (see Section VI-A.).
## A.  Examples
1)  Dynamic Power Allocation in AWGN Channels:Trans-
mitters communicate with associated receivers over a shared
AWGN  channel.  The  common  objective  is  to  maximize  the
sum  of  the  channel  capacity  of  each  receiver  under  noise
and  interference.  Channel  stateHcharacterizes  the  channel
condition of each possible link while the node statextakes
no effect. The instantaneous sum rate can be written as
f
i
(P(H),H,x) = log
## 
## 
## 
## 1 +
## |h
ii
## |
## 2
p
i
## (H
i
## )
## 1 +
## ∑
j∈N
i
## |h
ij
## |
## 2
p
j
## (H
j
## )
## 
## 
## 
## (7)
The  utility  function  can  be  set  asu
## 0
## (r) =r
## T
## 1oru
## 0
## (r) =
## ∑
m
i=1
log(r
i
## )
if fairness is considered. The constraint function
can be used to set a lower boundc
min
for the sum capacity,
i.e.u(r) =r−c
min
## ≥0.
2)  Dynamic Power Allocation with User Demands:When
considering  the  data  arrival  rate  of  each  node,xcan  be
incorporated to form the utility and constraint functions as
f
i
(P(H),H,x) = log
## 
## 
## 
## 1 +
## |h
ii
## |
## 2
p
i
## (H
i
## )
## 1 +
## ∑
j∈N
i
## |h
ij
## |
## 2
p
j
## (H
j
## )
## 
## 
## 
## −x
i
## .
## (8)
Therefore,  the  common  utility  function  can  be  defined  as
u
## 0
## (r) =r
## T
## 1+x
## T
1while the constraint function is defined
asu(r) =r
## T
## 1≥0.
3)  Distributed  Random  Access:In  wireless  local  area
networks  and  cellular  systems,  transmitters  contend  to  get
the access to a common access point (AP). The is commonly
done in a distributed manner via random access. Consider a
functionqwith binary output that determines channel access
decision based on transmission powers and channel states. The
actual transmission rate for transmitteridepends upon whether
or not collisions have occurred and can be written as
f
i
## (P(H),H)
## =c
i
## (h
i
## ,p
i
## (H
i
## ))q(p
i
## (H
i
## ),h
i
## )
## ∏
j6=i
## (1−q(p
j
## (H
j
## ),h
j
## )),(9)
where the functionc
i
## (h
i
## ,p
i
## (H
i
))defines the transmission rate,
the exact form of which is determined by the physical layer.
The  utility  functionu
## 0
## (r) =r
## T
1is  set  as  the  sum  of  the
actual transmission rates. The constraint function can be set
asu(r) =r
## T
## 1≥0.
## III.  AGGREGATIONGRAPHNEURALNETWORKS
To  paramaterize  the  power  allocation  policyP(H)in  a
manner that supports distributed decision making, we consider
the  use  of  a  localized  deep  learning  architecture  called  the
Aggregation  Graph  Neural  Network  (Agg-GNN).  We  begin
by  re-contextualizing  the  wireless  state  variablesHandx
as  states  on  a  collection  of  random  time-varying  graphs.
Consider a graphG:={V,E}with nodesV:={1,2,...,m}
corresponding to themtransmitters in the wireless network and
edgesE:={(i,j)|i,j= 1,2,...,m},  where  the  weighted
edge(i,j)corresponds to the strength of the channel between
a transmitteriand receiverr(j). From here, we may reinterpret
x(t) = [x
## 1
## ;x
## 2
## ;...;x
m
](t)as a signal supported on the nodes
and the sparse channel matrix
## ̃
## H(t)
as the weighted adjacency
matrix  of  a  graphG(t).  We  note  that  this  graph  structure
considers both current channel condition and the asynchronous
activation  patterns  of  each  node.  In  graph  signal  processing
literature,  the  matrix
## ̃
H(t)is  called  a  graph  shift  operator
## (GSO) [43].
## A.  Wireless Graph Aggregation Sequence
The basis of the Agg-GNN parameterization comes from a
graph diffusion, or aggregation, operation. A graph aggregation
of the node statesx(t)can be represented with an application
of the GSO matrixH(t), i.e.,
y
## (1)
## (t) :=
## ̃
## H(t)x(t−1).(10)
Observe  that  thei-th  element  ofy
## (1)
(t)in(10)can  be
obtained  locally  at  nodeiby  a  weighted  aggregation  of
node  state  information  from  its  immediate  neighbors,  i.e.
y
## (1)
i
## (t) =
## ∑
j∈N
i
## (t)
## |h
ij
## (t)|x
j
(t−1).  The  aggregated  signal
y
## (1)
(t)can  be  further  aggregated  at  next  transmission  step
t+ 1, corresponding to another graph shift operation
## ̃
## H(t+ 1).
The  resulting  aggregated  signal  is  given  byy
## (2)
## (t+ 1) =
## ̃
## H(t+ 1)y
## (1)
## (t) =
## ̃
## H(t+ 1)
## ̃
H(t)x(t−1). AfterKsuccessive
transmissions, we can obtain a sequence of shifted graph signals
y
## (0)
## (t),y
## (1)
## (t),...,y
## (K−1)
(t), wherey
## (0)
(t) :=x(t)and the
following elements defined as
y
## (k)
## (t) :=
## ̃
## H(t)y
## (k−1)
## (t−1) =
## [
k−1
## ∏
t
## ′
## =0
## ̃
## H(t−t
## ′
## )
## ]
x(t−k).
## (11)
We  again  emphasize  that  thei-th  element  of  any  aggregate
y
## (k)
(t)can be obtained locally by nodeioverktime steps

## 5
solely through local exchanges with its immediate neighbors
j∈N
i
## (t
## ′
## )fort
## ′
∈{t−k+ 1,...,t}. Thus we consider the
local aggregation sequence held at nodeias
y
i
## (t) = [y
## (0)
i
## (t);y
## (1)
i
## (t);...;y
## (K−1)
i
## (t)].(12)
We  cally
i
(t)in(12)thewireless  aggregation  sequence
collected  by  nodei,  as  the  elements  successively  collect
information of the active node and channel state information
of  the  global  wireless  network.  Further  observe  thaty
i
## (t)
is  constructed  using  precisely  the  local  delayed  information
structureH
i
(t)defined in(2)and thus can be used as an input
to a local allocation policyφ(H
i
,A). This aggregated signal
sequence  also  reflects  the  topology  information  because  the
components of the time sequence depend on the graph structure.
Thek-th element corresponds to the aggregated information
fromk-hop neighbors. We further notice that each active node
transmits  its  aggregated  information  once  per  time  slot  as
an  overhead  message.  While  inactive  nodes  cannot  transmit
signals,  they  can  still  receive  aggregated  information  which
can be forwarded to their neighboring nodes during their next
active phase.
## B.  Graph Neural Networks
The resulting Agg-GNN resource allocation policy can be
computed by nodeifrom its local aggregation sequencey
i
## (t).
Observe that, afterK−1successive aggregations over the wire-
less network, each node obtains a local temporally structured
sequence of state information that captures the fading channel
patterns of both its immediate neighborhood and delayed fading
channel  patterns  of  the  global  network.  Given  the  temporal
structure  ofy
i
(t),  we  implement  a  standard  Convolutional
Neural Network (CNN) architecture withLlayers. Formally,
the architecture begins with a linear transformation to produce
an  intermediate  output,  which  is  followed  by  a  pointwise
nonlinear  function.  By  applying  this  procedure  recursively,
for nodeiat thel-th layer we can get
y
il
## =σ
l
## [v
il
## ] =σ
l
## [A
l
y
i(l−1)
## ].(13)
Consider multiple features per layer, the output of thel−1-th
layer  can  be  written  as  a  combination  of  feature  sequences:
y
i(l−1)
## := [y
## 1
i(l−1)
## ;...;y
## F
l−1
i(l−1)
],  whereF
l−1
represents  the
number  of  features  in  thel−1-th  layer.  Likewise,  the
intermediate   output   of   thel-th   layer   can   be   written   as
v
il
## := [v
## 1
il
## ;...;v
## F
l
il
## ]. Letα
fg
l
## := [[α
fg
l
## ]
## 1
## ;...; [α
fg
l
## ]
## K
l
]be the
coefficients of aK
l
-tap linear filter which is used to process
theg-th feature ofl−1-th layer to produce featurev
fg
il
with
convolution. This can be explicitly written as
## [v
fg
il
## ]
n
## = [α
fg
l
## ∗y
g
i(l−1)
## ]
n
## =
## K
l
## ∑
k=1
## [α
fg
l
## ]
k
## [y
g
i(l−1)
## ]
n−k
## .(14)
Thel-th layer therefore producesF
l−1
## ×F
l
featuresv
fg
il
with
the  same  size  as  the  input.  By  aggregating  all  features  and
passing through a pointwise nonlinearity functionσ, thel-th
Algorithm  1Resource Allocation at Nodei
1:fort∈Zdo
2:ifNodeiis active,i∈A(t)then
3:Observe node statex
i
(t)and sety
## (0)
i
## (t) =x
i
## (t).
4:Nodeitransmits  sequence{y
## (k)
i
## (t−1)}
## K−2
k=0
to
transmitterj∈N
i
## (t).
5:Nodeiforms aggregation sequencey
i
(t)based on
information from its active neighbors.
## 6:
Nodeiupdates resource levelp
i
(t) =φ(H
i
(t),A) =
y
iL
## (t).
## 7:else
## 8:
Nodeireceives information from its active neighbors
and forms aggregation sequencey
i
## (t).
9:Nodeikeeps resource levelp
i
## (t) =p
i
## (t−1).
10:end if
11:end for
layer final output is
y
il
## =σ
l
## [v
f
il
## ] =σ
l
## 
## 
## F
l−1
## ∑
g=1
v
fg
il
## 
## 
## =σ
l
## 
## 
## F
l−1
## ∑
g=1
α
fg
l
## ∗y
g
i(l−1)
## 
## 
## .
## (15)
At the first layer, we can rewrite the output features from input
on nodeito show the involvement of graph structure as
## [y
fg
i1
## ]
n
## =
σ
## 1
## [
## K
## 1
## ∑
k=1
## [α
fg
## 1
## ]
k
## [
n−k−1
## ∏
m=0
## ̃
## H(t−m)x(t−n+k)
## ]
i
## ]
## .(16)
The filter parameters are shared across all the nodes. Grouping
all the parameters, we can get a filter tensor asA={α
fg
l
## }
l,f,g
## .
Therefore, the operator can be defined as
φ(H
i
(t),A) =y
iL
## (t).(17)
The output can be seen as the decentralized resource allocation
action at nodeiat timet. Functionφhere is shared across all
the nodes with the same filter tensorA, which means we train
a common GNN for all nodes other than a node-wise allocation
function. Each node input its own local information sequence
and get their corresponding resource allocation strategy. This
generality also leads to the transferability of our trained GNN,
which will be discussed in the following section. The detailed
operation of this resource allocation process for each node is
given in Algorithm 1. During the training phase, Algorithm 1
is implemented at each node to give performance feedbacks
when updating parameters in Agg-GNN.
Remark  2Observe  that  the  formation  of  the  aggregation
sequence in Algorithm 1 requires nodes exchange both channel
state informationh
ij
(t)and node state informationx
i
## (t)with
neighboring devices a total ofKtimes. We emphasize that,
while a total ofKexchanges are performed, only one exchange
is  needed  per  time  instancet,  thus  rendering  no  additional
overhead relative to decentralized methods with only single-
hop neighborhood exchanges [31]. Moreover, the number of
exchanges can be controlled via the channel thresholdη
## 0
that

## 6
i
j
## 1
j
## 2
j
## 3
j
## 4
k
## 1
k
## 2
i
j
## 1
j
## 2
j
## 3
j
## 4
h
ij
## 1
## (t)x
j
## 1
## (t−1)
h
ij
## 2
## (t)x
j
## 2
## (t−1)
h
ij
## 3
## (t)x
j
## 3
## (t−1)
i
j
## 1
j
## 2
j
## 3
j
## 4
k
## 1
k
## 2
h
j
## 3
k
## 1
## (t−1)x
k
## 1
## (t−2)
h
j
## 3
k
## 2
## (t−1)x
k
## 2
## (t−2)
Fig. 2: An example network at timetis shown with gray nodes inactive and blue nodes active (left). Nodeicollects information
from 1-hop neighbors (middle) and 2-hop neighbors (right). At timet, the neighbors of nodei, which are close enough toi
and also active, send directly their delayed node information{x
j
## 1
## (t−1),x
j
## 2
## (t−1),x
j
## 3
(t−1)}to nodeiwhich formy
## (1)
i
## (t).
The signaly
## (1)
j
## 3
(t−1)sent from nodej
## 3
to nodeiis actually formed by delayed information{x
k
## 1
## (t−2),x
k
## 2
## (t−2)}from
nodei’s 2-hop neighborsk
## 1
andk
## 2
, which may be inactive at timet.
sets the sparsity of the graph.
## IV.  PERMUTATIONEQUIVARIANCE
The Agg-GNN architecture detailed in(14)-(17)is advan-
tageous  for  decentralized  resource  allocation  not  only  in  its
distributed inference capabilities, but perhaps just as critically
in its adherence to an essential property of wireless networks.
In particular, general GNN architectures are known to maintain
anequivariance to permutationsof the underlying graph [41].
This property is indeed critical for autonomous decision making
policies in wireless networks, which are inherently dynamic in
their underlying topology. Given that learning is typically done
in a fixed environment or network, a notion oftransference
is needed for practical implementation in which the learned
policy must maintain strong performance even as the network
reconfigures over time.
In  this  section,  we  verify  the  permutation  equivariance
property of the Agg-GNN architecture with both synchronous
and asynchronous aggregation sequences. Moreover, we demon-
strate  the  same  permutation  equivariance  property  for  the
general decentralized resource allocation problem in(4)and
establish an optimality of an Agg-GNN policy across permuta-
tions of the wireless network, thus facilitating transference of
the proposed resource allocation policy across varying network
topologies of similar density.
To study the permutation equivariance in wireless networks,
recall that the graphHtogether with input signalxare drawn
randomly  from  a  joint  distributionm(H,x)and  the  output
is  written  as(17).  Consider  that  as  the  underlying  network
changes in topology, the joint stochastic process distribution
is  then  given  by  a  transformed  distributionˆm(
## ˆ
## H,
## ˆ
x)of  the
stochastic  process{
## ˆ
## H(t),
## ˆ
x(t)}
t∈Z
,  which  is  also  assumed
stationary. With a similar way to(2), the history information
## ˆ
Hcan be formulated as
## ˆ
## H
i
## (t) :=
## K−1
## ⋃
k=0
## {
## [
## ˆ
## H(t−k+ 1)]
jj
## ′
## ,[
## ˆ
x(t−k)]
j
## ′
## |(18)
j∈
## ˆ
## N
k−1
i
## (t),j
## ′
## ∈
## ˆ
## N
k
i
## (t)
## }
## ,
where the neighboring set can be defined similarly as
## ˆ
## N
i
## (t) =
## {[
## ˆ
## H(t)]
ij
## ≥η
## 0
## ,j∈ A(t)}
and
## ˆ
## N
k
i
## (t) :={j
## ′
## ∈
## ˆ
## N
j
## (t−k+
## 1),j∈
## ˆ
## N
k−1
i
(t)∩A(t)}.
For wireless network transformations we focus on the case
of  network  permutations.  In  particular,  we  define  a  set  of
permutation  matrices  of  dimensionmas  the  set  of  binary
matrices defined as
ψ={Π∈{0,1}
m×m
## :Π1=1,Π
## T
## 1=1}.(19)
Applying a permutation matrixΠ∈ψto a signalxasΠ
## T
x
indicates a reordering of elements in the vector. Likewise an
application to matrixHasΠ
## T
HΠindicates a corresponding
reordering  of  columns  and  rows.  In  the  setting  of  wireless
networks, this can be interpreted as the permutation of locations
or labels of the transmitters and paired receivers.
As  in  Section  II  we  import  a  function  setΦ(H,A)with
lower dimensional parameters. We first prove that the outputs
of the same filter tensor is permutation equivariant, which can
be stated as follows.
## Proposition  1
Consider graphsHand
## ˆ
Htogether with signals
xand
## ˆ
x,  we  have
## ˆ
## H=Π
## T
HΠand
## ˆ
x=Π
## T
xfor  some
permutation  matrixΠ.  The  sparsifying  matrixQis  also
permuted accordingly, which can be written as
## ˆ
## Q=Π
## T
## QΠ.
The output of the Agg-GNN with filterAto the pairs(H,x)
and(
## ˆ
## H,
## ˆ
x)are such that:
## Φ(
## ˆ
## H,A) =Π
## T
## Φ(H,A).(20)
This proposition states the inherent permutation equarvari-
ance property of the Agg-GNN due to the equivariant manner
in which the aggregation sequence is formed and the resulting
convolution structure. These results imply that an appropriately
permuted output is obtained from a permuted input.
This permutation equivariance is not only a valuable structure
for the parametrization to hold, but is moreover a fundamental
property  of  the  wireless  resource  allocation  problem  itself.
We  may  then  study  the  effect  that  a  permutation  brings  to
the  optimal  resource  allocation  problem.  In  order  to  do  so,
we first state the following assumptions thatu
## 0
andu(r)are

## 7
permutation invariant whilefis permutation equivariant, which
can be written explicitly as follows.
Assumption  1The utility functionu
## 0
and constraint function
u(r)are  permutation  invariant,  while  reward  functionfis
permutation equivariant, i.e.∀Π∈ψ,
u
## 0
## (Π
## T
r) =u
## 0
## (r)(21)
u(r)≥0↔u(Π
## T
r)≥0(22)
f(
## ˆ
## P,
## ˆ
## H,
## ˆ
x) =Π
## T
f(P,H,x),(23)
where
## ˆ
## H=Π
## T
## HΠ
and
## ˆ
x=Π
## T
xare  channel  state  and
node  state  permutations  respectively,  while
## ˆ
## P=Π
## T
## P
is  a
resource allocation permutation.
The above assumption means that if the nodes in the network
are  reordered,  the  utility  function  stays  the  same  and  the
constraint  functions  are  all  satisfied  as  well.  This  can  be
realized by carefully designingu
## 0
andu, but still holds for
many  common  cases  of  utilities  and  constraints.  Moreover,
the reward function is reordered accordingly to the permuted
nodes—a  property  held  for  common  reward  functions,  e.g.,
link capacity. We note that the examples given in SectionII-A
all satisfy this assumption.
Under this assumption, we may establish that the optimal,
unparameterized, resource allocation strategy of problem(4)
is  also  permutation  equivariant.  We  state  this  result  in  the
following proposition from [19].
Proposition  2Consider the wireless resource allocation prob-
lem in(4)for a wireless network given by the state distribution
m(H,x),  where  respective  functions  satisfy  Assumption  1.
Further consider a wireless network permuted by some matrix
Π∈ψ,  given  by  the  probability  distributionˆm(
## ˆ
## H,
## ˆ
x)of
the stochastic process{
## ˆ
## H(t),
## ˆ
x(t)}
t∈Z
, where
## ˆ
## H=Π
## T
## HΠ,
## ˆ
x=Π
## T
x, and
## ˆm(
## ˆ
## H,
## ˆ
x) = ˆm(Π
## T
## HΠ,Π
## T
x) =m(H,x).(24)
Further assume there exists a policy that is equivariant toΠ,
i.e.
## ˆ
## P(
## ˆ
## H) =Π
## T
## P(H).(25)
Then, the optimal resource allocation policyP
## ∗
(H)is permu-
tation equivariant, and thus satisfies:
u
## 0
## (
## ˆ
r) =u
## 0
## (r),u(
## ˆ
r)≥0↔u(r)≥0.(26)
## P
## ∗
## (
## ˆ
## H) =Π
## T
## P
## ∗
## (H).(27)
From the above proposition, we can see that the resource
allocation  strategy  follows  the  permutation  of  nodes  in  the
network, which is consistent with the intuition of how resource
allocation should adapt to structural changes in the network.
With  the  propositions  brought  out  above,  we  can  state  the
theorem from [19] as follows.
## Theorem  1
Consider the wireless resource allocation problem
in(5)for  a  wireless  network  given  by  the  state  distribution
m(H,x), where respective functions satisfy Assumption 1 and
the  parametrization  is  given  by  an  Agg-GNN  as  defined  in
(17). Further consider a wireless network permuted by some
matrixΠ∈ψ, given by a state distributionˆm(
## ˆ
## H,
## ˆ
x), where
## ˆ
## H=Π
## T
## HΠ,
## ˆ
x=Π
## T
x, and
## ˆm(
## ˆ
## H,
## ˆ
x) = ˆm(Π
## T
## HΠ,Π
## T
x) =m(H,x).(28)
Then,  the  solutions  for(5)A
## ∗
and
## ˆ
## A
## ∗
underˆm(
## ˆ
## H,
## ˆ
x)and
m(H,x)respectively satisfy
## ˆ
## A
## ∗
## =A
## ∗
## .(29)
Theorem 1 states that if two networks are permutations of
each other, they have the same optimal Agg-GNNs. Thus, an
Agg-GNN trained on a network with state distributionm(H,x)
can  be  transferred  to  one  with  state  distributionˆm(
## ˆ
## H,
## ˆ
x)
without  loss  of  optimality.  While  the  graph
## ˆ
Hand  signal
## ˆ
xthat compose the history information set
## ˆ
Hare different as
they follow another distribution, the implemented filter tensor
Akeeps the same. We call thistransferabilityof the trained
Agg-GNN. It is important to state this theorem as large scale
networks can be seen as permutations of each other. This notion
of transference is further explored numerically in Section VI.
## V.  PRIMAL-DUALTRAINING
The  optimal  Agg-GNN  for  allocating  resources  in  the
wireless network is specified by the optimal filter tensorA
## ∗
given in(5). To solve the constrained optimization problem, we
convert the constrained form in(5)to the so-called Lagrangian
function, i.e.,
L(A,r,λ,μ) =u
## 0
## (r)+
λ
## T
[E[f(Φ(H,A),H,x)]−r] +μ
## T
u(r),(30)
whereλ,μ≥0are introduced as the dual variables that penal-
ize constraint violation in(30). The resulting dual optimization
problem of(5)consists of maximizing and minimizingLwith
respect to the primal and dual variables, respectively, i.e.,
## [
## ˆ
## A
## ∗
## ,
## ˆ
r
## ∗
## ,λ
## ∗
## ,μ
## ∗
] = min
λ,μ≥0
max
## A,r
L(A,r,λ,μ).(31)
Observe in(31)that the optimal filter tensor of the dual problem
## ˆ
## A
## ∗
and associated expected rewards
## ˆ
r
## ∗
are found as the saddle
point  of  the  Lagrangian  function  with  dual  variablesλand
μ.  For  sufficiently  dense  parametrizations  it  can  be  shown
that dual-optimal filter tensor is close to that of the original
constrained problem in (5) [16].
The primal-dual method often employed is to alternatively
update  primal  and  dual  variables  with  gradient  ascent  and
descent respectively. Letτdenote an iteration index and >0
as the step-size. Due to the asynchronous activation patterns
of nodes, inactive nodes cannot utilize the current parameter
tensorA(τ). The centralized learner keeps and updatesA(τ),
while we further define the local copy at nodeiasA
i
## (τ). We
store all the local copies together asA(τ) :={A
i
## (τ)}
m
i=1
## . The
local copies are expressed are:
## A
i
## (τ) :=
## {
A(τ)ifi∈A(τ),
## A
i
(τ−1)ifi /∈A(τ).
## (32)

## 8
The primal updates are obtained by gradient ascent updates
on the Lagrangian function,
r(τ+ 1) =r(τ) +[∇
r
u
## 0
## (r(τ)) +∇
r
u(r(τ))μ(τ)−λ(τ)],
## (33)
A(τ+ 1) =A(τ) +[∇
## A
E[f(Φ(H,A),H,x)]]λ(τ).
## (34)
Likewise,  the  dual  variables  are  updated  by  performing
gradient descent iterations on the Lagrangian function,
μ(τ+ 1) = [μ(τ)−u(r(τ))]
## +
## ,(35)
λ(τ+ 1) =λ(τ)−[E[f(Φ(H,A),H,x)]−r(τ)].(36)
As  we  can  notice,(34)and(36)cannot  be  computed
without explicit knowledge of distributionm(H,x). This can be
resolved by using stochastic updates by sampling a realization
(H(τ),x(τ))and update according to:
A(τ+ 1) =A(τ)+
## [∇
## A
f(Φ(H(τ),A(τ)),H(τ),x(τ))]λ(τ),(37)
λ(τ+ 1) =λ(τ)−[f(Φ(H(τ),A(τ)),H(τ),x(τ))−r(τ)].
## (38)
To   implement(38),   we   can   use   the   observed   outcome
f(Φ(H(τ),A(τ)),H(τ),x(τ))directly  without  the  need  to
know the explicit model of functionf. However, for(37)we
need  the  gradient  offwhich  cannot  be  observed  from  the
system. We mimic the randomized policies employed in policy
gradient methods [44] and seeΦ(H,A)as a random variable
with probability distributionΨ(H,A). The gradient therefore
can be rewritten as
## ∇
## A
## E
## Φ
[f(Φ(H,A),H,x)] =
## E
## Φ
## [
f(Φ(H,A),H,x)∇
## A
logΨ(H,A)
## T
## ]
## .(39)
The unknown gradient offis replaced with the expectation
of  the  gradient  ofΨ,  which  can  be  set  by  assuming  a
common distributionΨ(H,A). With this gradient estimation
implemented,Acan be updated as
A(τ+ 1) =A(τ)+[f(Φ(H(τ),A(τ)),H(τ),x(τ))
## ∇
## A
logΨ(H(τ),A(τ))
## T
λ(τ)].(40)
The detailed algorithm for the primal-dual training of the
Agg-GNN  is  shown  in  Algorithm  2.  In  Step  2,  each  node
generates its own local sequence following Algorithm 1. To-
gether with current states, each node can compute the allocation
strategy and probe the systemf(Φ(H(τ),A(τ)),H(τ),x(τ)).
In Step 4, the primal-dual gradient updates are performed. The
process is repeated until convergence.
## Remark  3
We  note  here  that  the  training  of  the  allocation
function is done jointly at all nodes, which means that only
the data known by all the nodes are used to train the network.
All  the  nodes  are  working  collaboratively  to  maximize  the
same  global  objective  and  in  the  mean  time  sharing  the
network parameters. The execution of the allocation strategy is
decentralized at each node in the meanwhile. This framework
is often employed in many existing works due to its benefits
for resource cost and stability. The decision of each node is
still different due to different aggregation input sequence on
each node.
Remark  4We stress that the time index used in the primal-
dual  training  processτdoes  not  need  to  be  the  same  as
the execution time indext. That is, the training process can
be  performed  offline  using  any  sequence  of  state  samples
from previous experience or previously collected and stored
information. We use the separate indicesτandtto emphasize
this difference in time.
Algorithm  2Primal-Dual Training Method
1:forτ∈Zdo
## 2:
Transmitters generate aggregation sequence and decide
their  resource  levelsΦ(H(τ),A(τ))w.  Alg.  1  based
on current channel states and parameter set.
3:Observe rate feedbackf(Φ(H(τ),A(τ)),H(τ),x(τ))
4:Update primal and dual variables as (33)-(36)
r(τ) +[∇
r
u
## 0
## (r(τ)) +∇
r
u(r(τ))μ(τ)−λ(τ)],
## [μ(τ)−u(r(τ))]
## +
## ,
λ(τ)−[f(Φ(H(τ),A(τ)),H(τ),x(τ))−r(τ)],
A(τ) +[f(Φ(H(τ),A(τ)),H(τ),x(τ))
## ∇
## A
logΨ(H(τ),A(τ))
## T
λ(τ)]
5:end for
## VI.  NUMERICALEXPERIMENTS
In  this  section,  we  provide  a  numerical  study  of  the
performance  of  the  proposed  Agg-GNN  parametrization  for
decentralized  power  control  problem  amongmtransmitters
over  an  AWGN  channel  with  interference  as  presented  in
SectionII-A1. With utility function set as the sum-rate capacity,
constraint  function  can  be  set  as  the  maximum  total  power
budgetP
max
. The complete problem can be formulated as
r
## ∗
= max
p
m
## ∑
i=1
r
i
## (41)
s.t.r=E
## 
## 
## 
log
## 
## 
## 
## 1 +
## |h
ii
## (t)|
## 2
p
i
## (H
i
## (t))
## 1 +
## ∑
j∈N
it
## |h
ij
## (t)|
## 2
p
j
## (H
j
## (t))
## 
## 
## 
## 
## 
## 
## ,
## E[1
## T
p]≤P
max
,  p
i
## (H
i
## (t))∈{0,p
## 0
## }.
The  Agg-GNN  is  trained  in  a  model-free  manner  using  the
primal-dual policy gradient method presented in Algorithm 2
in a variety of representative wireless network scenarios. In all
cases, we verify its performance by comparing against a set
of both model-based and model-free baseline power allocation
methods.
A.  Synchronous setting
We begin by studying the wireless ad-hoc networks where
each  transmitter  has  a  unique  receiver,  i.e.m=n,  and

## 9
assume that nodes operate on synchronous clocks, i.e.A(t)≡
## {1,...,m}
.  To  construct  this  network,  we  first  dropm
transmitters  randomly  uniformly  within  the  range  ofa
i
## ∈
## [−m,m]
## 2
,i= 1,2...,m.  Each  paired  receiver  is  located
randomly  withinb
i
## ∈[a
i
## −m/4,a
i
## +m/4]
## 2
.  The  fading
channel state is composed of a large-scale pathloss gain and a
random fast fading gain, which can be written ash
ij
## =h
l
ij
h
f
ij
## ,
h
l
ij
## =‖a
i
## −b
j
## ‖
## −2.2
, the real and imaginary part at initial time
ish
fr
ij
## (0),h
fi
ij
(0)∼N(0,1)as(6)indicates. The relativity of
channel coefficients is measured byδwhich is set as0.3in
this scenario.
By  employing  the  algorithm  we  present  in  Algorithm  2,
we train an Agg-GNN withL= 10hidden layers, each with
## F
l
= 1filter  with  lengthK
l
= 10and  a  standard  ReLu
nonlinear activation function, i.e.σ(y) = [y]
## +
. The final layer
normalizes the outputs through a sigmoid function. The number
of total parameters trained therefore is 100 which is invariant
to the size of wireless networks. We compare our algorithm
with three existing heuristic methods for solving the problem
stated in (41):
•WMMSE [31] in a distributed setting with fixed number
of iterations per allocation decision. This is amodel-based
approach that assumes knowledge of the capacity function
in (41),
•Equal power allocation, i.e. assignP
max
/mto all trans-
mitters,
## •
Random full power allocation, i.e. each transmitter trans-
mits with full powerp
## 0
with probabilityP
max
## /(p
## 0
m).
In [31], the information exchange complexity is controlled by
setting a maximum number of iterations in the algorithm. Simi-
larly, in our algorithm Agg-GNN, the complexity of information
exchanges is measured by the maximal neighborhood range. To
compare these two distributed algorithms, we set the number of
iterations and maximal hop size as the same. Finally, we also
compare  with  the  existing  Selection  Graph  Neural  Network
method [19], which we stress is acentralizedimplementation.
The network is set withL= 10hidden layers, each withF
l
## = 1
graph filter of lengthK
l
= 10. The centralized GNN is trained
in the same model-free manner as used for the Agg-GNN.
In Figure 3 we show the performance through the learning
process of the above mentioned algorithms under a medium
scale network system withm= 25transmitter-receiver pairs. It
can be seen that Agg-GNN outperforms all decentralized meth-
ods while almost matching the performance of the centralized
Sel-GNN  method. The  primal-dual  training process  of  Agg-
GNN converges slower than that of Sel-GNN due to limited
local  information.  While  the  Agg-GNN  performance  gain
over WMMSE is small, the performance gain is nonetheless
achieved  in  a  model-free  manner.  In  Figure  4  we  show  the
same comparison with a larger network setting withm= 50
pairs. Here, the Agg-GNN matches the performance of the Sel-
GNN and significantly outperforms all decentralized baseline
methods. These results suggest a greater opportunity for gain
over  existing  heuristics  in  larger  network  scenarios.  To  be
sure of constraints satisfaction, we further check the constraint
violation  during  the  primal-dual  training  process  for  these
two scenarios of Agg-GNN. The result is shown in Figure 5,
demonstrating proper satisfaction in both network scenarios.
## 0500010000    15000    20000    25000    30000    35000    40000
## 0
## 0.5
## 1
## 1.5
## 2
## 2.5
## 3
## 3.5
## 4
## 4.5
Fig. 3: Performance comparison during training for 25 nodes
with 5 hops.
## 0500010000150002000025000300003500040000
## 0
## 0.5
## 1
## 1.5
## 2
## 2.5
## 3
## 3.5
Fig. 4: Performance comparison during training for 50 nodes
with 6 hops.
Next, we study the performance of Agg-GNN with differ-
ent  values  of  maximal  neighborhood  range  under  different
coherence time settings. Figure 6 shows the final performance
of  Agg-GNN  with  respect  to  the  length  of  aggregation,  i.e.
K. We can see that the performance would converge after a
certain aggregation length, which indicates only finite number
of  information  exchanges  are  needed  for  a  large  network.
This value tends to indicate the diameter of the network. The
coherence  time  can  be  reflected  byδin  the  channel  model
(6). Asδgets smaller, the correlation between each time step
becomes stronger. Aggregation information of the same length
therefore helps more to make current decision. As is shown in
Figure 6, the performance increases asδgets smaller and there
is greater correlation in delayed channel state information—see
Remark 1. The relative sum of capacity indicates the ratio of the
sum of capacity achieved by Agg-GNN to that of WMMSE so
as to normalize the difference caused by the change of channel
distributions.

## 10
## 0500010000150002000025000300003500040000
## -50
## -40
## -30
## -20
## -10
## 0
## 10
## 20
## 30
## 40
## 50
Fig. 5: Constraint violation of Agg-GNN during the learning
process for 25 nodes and 50 nodes ad-hoc networks.
## 23456789
## 0.95
## 1
## 1.05
## 1.1
## 1.15
## 1.2
## 1.25
Fig. 6: Performance comparison of different hop sizes for 25
nodes ad-hoc networks.
B.  Asynchronous setting
We  next  evaluate  the  performance  of  the  Agg-GNN  and
primal-dual learning method for decentralized resource alloca-
tion under the asynchronous setting. We model this asynchrony
of  working  and  sleeping  patterns  of  different  transmitters
by  considering  a  collection  ofN
act
active  subsets  denoted
as{A
i
## }
## N
act
i=1
,  whereA
i
⊆ {1,2,...,m}for  alli.  In  our
simulations such subsets are generated randomly. At each time
t, we randomly draw a set of active nodesA(t)∈{A
i
## }
## N
act
i=1
## .
Under the asynchronous setting, we demonstrate the perfor-
mance of the Agg-GNN relative to baseline methods during
the  primal-dual  training  process  in  Figure  7  for  50  nodes
setting. We set the number of active nodes at each time step
to be a Poisson distributed random variable withλ= 25. To
be consistent with the comparison, here the Equal, Random
and WMMSE algorithms are set to update resource allocation
actions  everym/λ= 2time  slots.  Observe  that,  while  the
performance degrades relative to the synchronous setting, the
## 0500010000    15000    20000    25000    30000    35000    40000
## 0
## 0.5
## 1
## 1.5
## 2
## 2.5
## 3
Fig.  7:  Performance  comparison  for  50  nodes  in  an  asyn-
chronous setting.
Agg-GNN  still  either  meets  or  exceeds  the  performance  of
the  non-GNN  baseline  methods.  It  can  further  be  observed
that,  due  to  the  additional  noise  in  random  wake  patterns,
there  is  greater  oscillation  in  the  convergence  curves  in  the
asynchronous setting.
## C.  Transference
In this section we study the transference of the learned graph
neural network by training the Agg-GNN in a fixed wireless
network  and  observing  the  performance  on  new  randomly
drawn networks of the same or increasing size. As we have
presented in Theorem 1, an Agg-GNN remains optimal across
permutations of a wireless network. Thus, we may expect that
an Agg-GNN trained to exhibit strong performance on a single
network should exhibit strong performance on new networks,
given that they are close to the original network up to some
permutations. Here we investigate the transference capabilities
on the randomly drawn networks with equal size and density as
shown in Figure 8 and Figure 9 for networks of sizem= 25
andm= 50respectively. The histograms show the empirical
distribution of sum-of-rate achieved under randomly generated
networks. We can see from the results that the learned Agg-
GNN performs well on another network, as suggested by the
permutation equivariance of the policy.
Another form of transference that is critical for the imple-
mentation of learning models in large scale wireless networks
is  a  transferenceacross  scale,  by  which  the  performance
of  an  Agg-GNN  is  evaluated  in  new  networks  with  fixed
density but varying increasing size. In other words, we train
a  neural  network  on  a  network  withmnodes  and  evaluate
on  a  network  withm
## ′
nodes.  Recall  that  the  Agg-GNN  is
fully specified by the filter tensorA, which acts directly on
the aggregation sequence and can therefore be implemented
directly  on  networks  (i.e.  graphs)  of  any  size.  To  keep  the
network density fixed, we drop the transmitters randomly at
a
i
## ∈[−
## √
mm
## ′
## ,
## √
mm
## ′
## ]
## 2
and  its  correspondent  receiver  at
b
i
## ∈[a
i
## −m/4,a
i
## +m/4]
## 2
. We explore the performance of
the  learned  Agg-GNN  in  networks  of  increasing  size.  Agg-
GNNs are trained on networks of sizem= 25andm= 50
respectively,  and  the  performances  are  shown  in  Figure  10

## 11
Fig.  8:  Performance  comparison  in  other  randomly  drawn
networks of equal size withm= 25.
Fig.  9:  Performance  comparison  in  other  randomly  drawn
networks of equal size withm= 50.
and Figure 11 in randomly drawn networks of increasingm
## ′
relative to heuristic baselines. It can be observed that even with
the network size increasing, the original Agg-GNN with a fixed
number of trained parameters continues to outperform other
heuristic  methods.  This  indicates  that  Agg-GNNs  are  more
efficient  in  parameter  size  than  traditional  neural  networks
due to the structural properties imposed in the architecture as
we have discussed in Section II. The demonstrated capability
of  transferring  across  scale  suggests  that,  while  fully  large
scale  wireless  networks  may  be  difficult  to  access  during
the  training  process,  it  is  sufficient  to  train  an  Agg-GNN
on  a  representative  smaller  network  given  their  permutation
equivariance and stability properties.
D.  Multi-cell interference network
Lastly, we consider the cellular network scenario wheren
base stations servemcellular users which are distributed evenly
## 50100150200250300
## 2
## 2.5
## 3
## 3.5
## 4
## 4.5
Fig.  10:  Performance  comparison  in  larger  randomly  drawn
networks of equal density withm= 25.
## 50100150200250300
## 1.6
## 1.8
## 2
## 2.2
## 2.4
## 2.6
## 2.8
## 3
## 3.2
## 3.4
Fig.  11:  Performance  comparison  in  larger  randomly  drawn
networks of equal density withm= 50.
around the correspondent base station. In Figure 12, we show
the performance of Agg-GNN compared with other methods
during the training process on a network ofn= 5cells and
m= 50users.  We  can  see  that  Agg-GNN  still  outperforms
other methods in this large and practical network setting. In
Figure 13, performance are compared with different values of
maximal neighborhood range. We can see that the performance
also  converges  after  a  certain  length.  With  more  channels
involved  in  this  cellular  setting,  the  minimum  number  of
information exchanges is also larger compared to the previous
adhoc setting.
## VII.  CONCLUSION
We consider the problem of decentralized resource alloca-
tions  in  wireless  networks.  By  parameterizing  the  resource
allocation  function,  we  can  train  a  graph  neural  network
with primal-dual model-free learning method. Each node can
get locally aggregated information from its active neighbors

## 12
## 0500010000150002000025000300003500040000
## 0
## 0.5
## 1
## 1.5
## 2
## 2.5
## 3
## 3.5
Fig. 12: Performance comparison during training for 5 BS and
50 Users. (Hop size=8).
## 56789    10   11   12   13   14   15   16
## 2.85
## 2.9
## 2.95
## 3
## 3.05
Fig. 13: Performance comparison of different hop sizes for 50
users in cellular setting.
with some delay, which incorporates the underlying network
structure  of  the  system.  We  consider  both  synchronous  and
asynchronous settings by involving heterogeneous working pat-
terns for each node. We propose a policy based on Aggregation
Graph Neural Networks, whose dimension does not scale with
network size and can be implemented over the air. We further
prove  the  algorithm  preserves  the  permutation  equivariance
with  respect  to  the  network  structure.  We  verify  our  results
with  a  series  of  numerical  simulation  results  demonstrating
strong performance and transference.
## APPENDIXA
## PROOF OFPROPOSITION1
Proof.We first begin with the simple version omitting the
time  stamps  and  a  constantHmatrix.  We  look  at  the  layer
l= 1and  take  the  input
## ˆ
y
i0
## = [[
## ˆ
x]
i
## ,[
## ˆ
## H
## ˆ
x]
i
## ,...,[
## ˆ
## H
## K−1
## ˆ
x]
i
## ].
At nodei, the output of the first layer is given by:
## ˆ
y
i1
## =σ
## 1
## [α
## 1
## ∗
## ˆ
y
i0
## ]
## =σ
## 1
## [α
## 1
## ∗[[
## ˆ
x]
i
## ; [
## ˆ
## H
## ˆ
x]
i
## ;...[
## ˆ
## H
## K−1
## ˆ
x]
i
## ]].
First we realize that for a generalk, we have:
## ˆ
## H
k
## =Π
## T
## HΠΠ
## T
## HΠ...Π
## T
## HΠ=Π
## T
## H
k
## Π,
due to the fact thatΠΠ
## T
=I. By inserting the definition of
## ˆ
x, we can get
## ˆ
y
i1
## =σ
## 1
## [α
## 1
## ∗[[Π
## T
x]
i
## ; [Π
## T
## Hx]
i
## ;...[Π
## T
## H
## K−1
x]
i
## ]]
## =σ
## 1
## [α
## 1
## ∗[Π
## T
## Y]
i
## ] =σ
## 1
## [[α
## 1
## ∗(Π
## T
## Y)]
i
## ],
whereY(t)stands for a matrix representation of the sequences
of signals:
## Y(t) := [y
## (0)
## (t),y
## (1)
## (t),...,y
## (K−1)
## (t)].(42)
As the convolution and matrix permutation are linear operations,
we can get:
## ˆ
y
i1
## =σ
## 1
## [[Π
## T
## (α
## 1
## ∗Y)]
i
## ] =σ
## 1
## [Π
## T
## [α
## 1
## ∗Y]
i
## ]
## =Π
## T
σ
## 1
## [α
## 1
## ∗y
i0
## ] =Π
## T
y
i1
## ,(43)
wherey
i1
is  the  output  of  the  first  layer  under  unpermuted
inputs.(43)is derived based on the pairwise operationσ. As
we  have  shown  the  output  of  a  single  layer  is  permutation
equivalent to its input, it can be concluded that the output of
layersl= 2,3,...,Lis also permutation equivalent.
Moreover,  the  exponent  of  the  constantHmatrix  can  be
replaced with a product sequence of time varyingH(t)matrix
with the equalities still hold, i.e.
k−1
## ∏
i=1
## ˆ
## H(t−i)
## ˆ
x(t−k) =Π
## T
k−1
## ∏
i=1
## H(t−i)x(t−k).(44)
In  addition,  the  input  history  information  we  consider  is
actually  a  limited  channel  matrix  represented  by(1).  With
## ˆ
## Q=Π
## T
QΠ, it can be derived that:
## ˆ
## H(t)◦
## ˆ
Q(t) =Π
## T
H(t)Π◦Π
## T
Q(t)Π=Π
## T
(H(t)◦Q(t))Π.
## (45)
Based  on  our  previous  setting,H(t)◦Q(t) =
## ̃
H(t)can  be
seen as an equivalent channel matrix and the above derivation
process still holds. This therefore comes to the conclusion that
## Φ(
## ˆ
## H,A) =Π
## T
## Φ(H,A).
## APPENDIXB
## PROOF OFPROPOSITION2
Proof.To  prove(26)holds,  we  need  to  first  prove  that
## ˆ
r=Π
## T
r. To begin with, we have:
## ˆ
r=
## ∫
f
## (
## ˆ
## P(
## ˆ
## H),
## ˆ
## H,
## ˆ
x
## )
dˆm(
## ˆ
## H,
## ˆ
x).(46)
Combining with the assumption that
## ˆ
## P(
## ˆ
## H) =Π
## T
P(H), we
can get
## ˆ
r=
## ∫
f
## (
## Π
## T
## P(H),
## ˆ
## H,
## ˆ
x
## )
dˆm(
## ˆ
## H,
## ˆ
x).(47)

## 13
Implement the change of variables of
## ˆ
## Hand
## ˆ
xto get
## ˆ
r=
## ∫
f
## (
## Π
## T
## P(H),Π
## T
## HΠ,Π
## T
x
## )
dˆm(Π
## T
## HΠ,Π
## T
x).
## (48)
With the assumption that functionfis permutation equivariant,
there  isf
## (
## Π
## T
## P(H),Π
## T
## HΠ,Π
## T
x
## )
## =Π
## T
f(P(H),H,x).
Together with (24), this leads to:
## ˆ
r=
## ∫
## Π
## T
f(P(H),H,x)dm(H,x).(49)
Taking the permutation matrix out of the integration we can
get
## ˆ
r=Π
## T
r.(50)
With permutation invariance assumptions ofu
## 0
## (r)andu(r),
result(26)can be derived directly. Therefore, the permutations
of  the  network  and  its  correspondent  resource  allocation
functions result in rewards with the same utility, which indicates
(27) holds.
## APPENDIXC
## PROOF OFTHEOREM1
Proof.For problem(5), suppose that we have the optimal
solution  for  distributionm(H,x)asA
## ∗
with  the  optimal
strategy and reward denoted asΦ(H,A
## ∗
## )andr
## ∗
respectively.
Permute the network with matrixΠ∈ψ, based on Proposition
1, the parameterized allocation strategy satisfies:
## Φ(
## ˆ
## H,A
## ∗
## ) =Π
## T
## Φ(H,A
## ∗
## ).(51)
Following the derivation from (46) to (50),
## ˆ
r=
## ∫
f
## (
## Φ(
## ˆ
## H,A
## ∗
## ),
## ˆ
## H,
## ˆ
x
## )
dˆm(
## ˆ
## H,
## ˆ
x)(52)
## =Π
## T
r=
## ∫
f(Φ(H,A
## ∗
),H,x)dm(H,x).(53)
With the permutation invariance ofu
## 0
, we haveu(r) =u(
## ˆ
r).
Similarly, we suppose the optimal solution for distribution
## ˆm(
## ˆ
## H,
## ˆ
x)is
## ˆ
## A
## ∗
and we have that:
## Φ(
## ˆ
## H,
## ˆ
## A
## ∗
## ) =Π
## T
## Φ(H,
## ˆ
## A
## ∗
## ).(54)
## ˆ
r
## ∗
## =
## ∫
f
## (
## Φ(
## ˆ
## H,
## ˆ
## A
## ∗
## ),
## ˆ
## H,
## ˆ
x
## )
dˆm(
## ˆ
## H,
## ˆ
x)(55)
## =Π
## T
r=
## ∫
f
## (
## Φ(H,
## ˆ
## A
## ∗
),H,x
## )
dm(H,x).(56)
The utility function here satisfiesu(r) =u(
## ˆ
r
## ∗
## ).
## ˆ
r
## ∗
is optimal
forˆm(
## ˆ
## H,
## ˆ
x)andris feasible, whiler
## ∗
is optimal form(H,x)
andris feasible, we have
u
## 0
## (
## ˆ
r
## ∗
## )≥u
## 0
## (
## ˆ
r) =u
## 0
## (r
## ∗
## ),u
## 0
## (r
## ∗
## )≥u
## 0
## (r) =u(r
## ∗
## ).(57)
Therefore,  the  inequalities  must  be  equalities,  which  means
## A
## ∗
is  optimal  forˆm(
## ˆ
## H,
## ˆ
x)and
## ˆ
## A
## ∗
is  optimal  form(H,x).
This concludes the proof.
## REFERENCES
## [1]
Z. Wang, M. Eisen, and A. Ribeiro, “Decentralized wireless resource
allocation with graph neural networks,” in2020 54th Asilomar Conference
on Signals, Systems, and Computers.    IEEE, 2020, pp. 299–303.
## [2]
——, “Unsupervised learning for asynchronous resource allocation in
ad-hoc wireless networks,” inICASSP 2021-2021 IEEE International
Conference on Acoustics, Speech and Signal Processing (ICASSP).   IEEE,
2021, pp. 8143–8147.
## [3]
A. Ribeiro, “Optimal resource allocation in wireless communication and
networking,”J Wireless Com Network, no. 272, 2012.
[4]J. Zhang and D. Zheng, “A stochastic primal-dual algorithm for joint flow
control and mac design in multi-hop wireless networks,” inInformation
Sciences and Systems, 2006 40th Annual Conference on.    IEEE, 2006,
pp. 339–344.
[5]X. Wang, T. Chen, X. Chen, X. Zhou, and G. B. Giannakis, “Dynamic
resource allocation for smart-grid powered mimo downlink transmissions,”
IEEE Journal on Selected Areas in Communications, vol. 34, no. 12, pp.
## 3354–3365, 2016.
## [6]
A.  Khalili,  S.  Akhlaghi,  H.  Tabassum,  and  D.  W.  K.  Ng,  “Joint  user
association  and  resource  allocation  in  the  uplink  of  heterogeneous
networks,”IEEE  Wireless  Communications  Letters,  vol.  9,  no.  6,  pp.
## 804–808, 2020.
[7]C. S. Chen, K. W. Shum, and C. W. Sung, “Round-robin power control for
the weighted sum rate maximisation of wireless networks over multiple
interfering links,”European Transactions on Telecommunications, vol. 22,
no. 8, pp. 458–470, 2011.
## [8]
## A. K. Sangaiah, A. A. R. Hosseinabadi, M. B. Shareh, S. Y. Bozorgi Rad,
A.  Zolfagharian,  and  N.  Chilamkurti,  “Iot  resource  allocation  and
optimization  based  on  heuristic  algorithm,”Sensors,  vol.  20,  no.  2,
p. 539, 2020.
[9]A.  Liu,  V.  K.  Lau,  and  B.  Kananian,  “Stochastic  successive  convex
approximation for non-convex constrained stochastic optimization,”IEEE
Transactions on Signal Processing, vol. 67, no. 16, pp. 4189–4203, 2019.
[10]Y. K. Tun, A. Ndikumana, S. R. Pandey, Z. Han, and C. S. Hong, “Joint
radio resource allocation and content caching in heterogeneous virtualized
wireless networks,”IEEE Access, vol. 8, pp. 36 764–36 775, 2020.
[11]D. Xu, X. Che, C. Wu, S. Zhang, S. Xu, and S. Cao, “Energy-efficient
subchannel  and  power  allocation  for  hetnets  based  on  convolutional
neural network,”arXiv preprint arXiv:1903.00165, 2019.
## [12]
H.  Sun,  X.  Chen,  Q.  Shi,  M.  Hong,  X.  Fu,  and  N.  D.  Sidiropoulos,
“Learning to optimize: Training deep neural networks for wireless resource
management,”IEEE Transactions on Signal Processing, vol. 66, no. 20,
pp. 5438–5453, 2018.
[13]——, “Learning to optimize: Training deep neural networks for interfer-
ence management,”IEEE Transactions on Signal Processing, vol. 66,
no. 20, pp. 5438–5453, 2018.
[14]Z.  Xu,  Y.  Wang,  J.  Tang,  J.  Wang,  and  M.  C.  Gursoy,  “A  deep
reinforcement  learning  based  framework  for  power-efficient  resource
allocation  in  cloud  rans,”  in2017  IEEE  International  Conference  on
Communications (ICC).    IEEE, 2017, pp. 1–6.
[15]W.  Lee,  M.  Kim,  and  D.-H.  Cho,  “Deep  power  control:  Transmit
power  control  scheme  based  on  convolutional  neural  network,”IEEE
Communications Letters, vol. 22, no. 6, pp. 1276–1279, 2018.
## [16]
M. Eisen, C. Zhang, L. F. Chamon, D. D. Lee, and A. Ribeiro, “Learning
optimal resource allocations in wireless systems,”IEEE Transactions on
Signal Processing, vol. 67, no. 10, pp. 2775–2790, 2019.
[17]W.  Cui,  K.  Shen,  and  W.  Yu,  “Spatial  deep  learning  for  wireless
scheduling,”IEEE Journal on Selected Areas in Communications, vol. 37,
no. 6, pp. 1248–1261, 2019.
[18]M.  Lee,  G.  Yu,  and  G.  Y.  Li,  “Graph  embedding  based  wireless  link
scheduling with few training samples,”arXiv preprint arXiv:1906.02871,
## 2019.
[19]M. Eisen and A. R. Ribeiro, “Optimal wireless resource allocation with
random  edge  graph  neural  networks,”IEEE  Transactions  on  Signal
## Processing, 2020.
[20]N. Naderializadeh, M. Eisen, and A. Ribeiro, “Wireless power control
via counterfactual optimization of graph neural networks,”arXiv preprint
arXiv:2002.07631, 2020.
## [21]
J. Guo and C. Yang, “Structure of deep neural networks with a priori
information  in  wireless  tasks,”  inICC  2020-2020  IEEE  International
Conference on Communications (ICC).    IEEE, 2020, pp. 1–6.
## [22]
Y. Shen, Y. Shi, J. Zhang, and K. B. Letaief, “Graph neural networks for
scalable radio resource management: Architecture design and theoretical
analysis,”arXiv preprint arXiv:2007.07632, 2020.
[23]A. Chowdhury, G. Verma, C. Rao, A. Swami, and S. Segarra, “Unfolding
wmmse using graph neural networks for efficient power allocation,”IEEE
Transactions on Wireless Communications, 2021.
[24]——,  “Efficient  power  allocation  using  graph  neural  networks  and
deep algorithm unfolding,” inICASSP 2021-2021 IEEE International
Conference on Acoustics, Speech and Signal Processing (ICASSP).   IEEE,
2021, pp. 4725–4729.

## 14
## [25]
T. Jiang, H. V. Cheng, and W. Yu, “Learning to reflect and to beamform
for intelligent reflecting surface with implicit channel estimation,”IEEE
Journal on Selected Areas in Communications, 2021.
## [26]
Q. Hu, Y. Cai, Q. Shi, K. Xu, G. Yu, and Z. Ding, “Iterative algorithm
induced deep-unfolding neural networks: Precoding design for multiuser
mimo systems,”IEEE Transactions on Wireless Communications, vol. 20,
no. 2, pp. 1394–1410, 2020.
[27]Q. Hu, Y. Liu, Y. Cai, G. Yu, and Z. Ding, “Joint deep reinforcement
learning  and  unfolding:  Beam  selection  and  precoding  for  mmwave
multiuser mimo with lens arrays,”IEEE Journal on Selected Areas in
## Communications, 2021.
[28]A.  Viterbi,CDMA:  Principles  of  Spread  Spectrum  Communication.
## Pearson, 1995.
[29]A.  Chavez,  A.  Moukas,  and  P.  Maes,  “Challenger:  A  multi-agent
system for distributed resource allocation,” inProceedings of the first
international conference on Autonomous agents, 1997, pp. 323–331.
[30]M.  Belleschi,  G.  Fodor,  and  A.  Abrardo,  “Performance  analysis  of  a
distributed resource allocation scheme for d2d communications,” in2011
ieee globecom workshops (gc wkshps).    IEEE, 2011, pp. 358–362.
[31]Q. Shi, M. Razaviyayn, Z.-Q. Luo, and C. He, “An iteratively weighted
mmse  approach  to  distributed  sum-utility  maximization  for  a  mimo
interfering broadcast channel,”IEEE Transactions on Signal Processing,
vol. 59, no. 9, pp. 4331–4340, 2011.
[32]U. Challita, L. Dong, and W. Saad, “Proactive resource management in lte-
u systems: A deep learning perspective,”arXiv preprint arXiv:1702.07031,
## 2017.
## [33]
X. Li, J. Fang, W. Cheng, H. Duan, Z. Chen, and H. Li, “Intelligent power
control for spectrum sharing in cognitive radios: A deep reinforcement
learning approach,”IEEE access, vol. 6, pp. 25 463–25 473, 2018.
## [34]
O. Naparstek and K. Cohen, “Deep multi-user reinforcement learning for
distributed dynamic spectrum access,”IEEE Transactions on Wireless
Communications, vol. 18, no. 1, pp. 310–323, 2018.
## [35]
J.  Kim,  J.  Park,  J.  Noh,  and  S.  Cho,  “Completely  distributed  power
allocation using deep neural network for device to device communication
underlaying lte,”arXiv preprint arXiv:1802.02736, 2018.
[36]P. de Kerret, D. Gesbert, and M. Filippone, “Team deep neural networks
for interference channels,” in2018 IEEE International Conference on
Communications Workshops (ICC Workshops).    IEEE, 2018, pp. 1–6.
[37]H. Ye, G. Y. Li, and B.-H. F. Juang, “Deep reinforcement learning based
resource  allocation  for  v2v  communications,”IEEE  Transactions  on
Vehicular Technology, vol. 68, no. 4, pp. 3163–3173, 2019.
[38]N. Zhao, Y.-C. Liang, D. Niyato, Y. Pei, M. Wu, and Y. Jiang, “Deep
reinforcement  learning  for  user  association  and  resource  allocation
in  heterogeneous  cellular  networks,”IEEE  Transactions  on  Wireless
Communications, vol. 18, no. 11, pp. 5141–5152, 2019.
[39]Y.  S.  Nasir  and  D.  Guo,  “Multi-agent  deep  reinforcement  learning
for dynamic power allocation in wireless networks,”IEEE Journal on
Selected Areas in Communications, vol. 37, no. 10, pp. 2239–2250, 2019.
[40]N.  Naderializadeh,  J.  Sydir,  M.  Simsek,  and  H.  Nikopour,  “Resource
management in wireless networks via multi-agent deep reinforcement
learning,”arXiv preprint arXiv:2002.06215, 2020.
[41]F.  Gama,  A.  G.  Marques,  G.  Leus,  and  A.  Ribeiro,  “Convolutional
neural  network  architectures  for  signals  supported  on  graphs,”IEEE
Transactions on Signal Processing, vol. 67, no. 4, pp. 1034–1049, 2019.
[42]E. Tolstaya, F. Gama, J. Paulos, G. Pappas, V. Kumar, and A. Ribeiro,
“Learning decentralized controllers for robot swarms with graph neural
networks,” inConference on robot learning.   PMLR, 2020, pp. 671–682.
[43]A. Sandryhaila and J. M. Moura, “Big data analysis with signal processing
on graphs,”IEEE Signal Processing Magazine, vol. 31, no. 5, pp. 80–90,
## 2014.
[44]R. S. Sutton, D. A. McAllester, S. P. Singh, and Y. Mansour, “Policy
gradient methods for reinforcement learning with function approximation,”
inAdvances in neural information processing systems, 2000, pp. 1057–
## 1063.

## 1
## Learning Decentralized Wireless Resource
Allocations with Graph Neural Networks
Zhiyang WangMark EisenAlejandro Ribeiro
Abstract—We consider the broad class of decentralized optimal
resource  allocation  problems  in  wireless  networks,  which  can
be  formulated  as  a  constrained  statistical  learning  problems
with  a  localized  information  structure.  We  develop  the  use  of
Aggregation Graph Neural Networks (Agg-GNNs), which process
a sequence of delayed and potentially asynchronous graph aggre-
gated state information obtained locally at each transmitter from
multi-hop  neighbors.  We  further  utilize  model-free  primal-dual
learning methods to optimize performance subject to constraints
in the presence of delay and asynchrony inherent to decentralized
networks. We demonstrate a permutation equivariance property
of  the  resulting  resource  allocation  policy  that  can  be  shown  to
facilitate  transference  to  dynamic  network  configurations.  The
proposed framework is validated with numerical simulations that
exhibit  superior  performance  to  baseline  strategies.
Index Terms—Resource allocation, decentralized, graph neural
networks,  deep  learning
## I.  INTRODUCTION
Rapid growth of user demand and number of access devices
strains the ability of wireless systems to meet quality of service
requirements.  This  challenge  calls  for  the  use  of  optimal
resource allocation policies that make the best possible use of
available bandwidth and power resources [3]. Optimal policies
are, however, intractable to find in all but the simplest scenarios.
In practice, heuristics that try to approximate optimal policies
are used instead in both convex and non-convex conditions; see,
e.g., [4]–[10]. Recent years have seen increasingly successful
attempts at usinglearnedheuristics where a model is trained
to find good resource allocations. Learned heuristics can often
outperform designed heuristics but they also have some other
advantages.  They  are  computationally  less  costly  [11]–[13].
They  can  learn  from  interactions  with  the  environment  and
are  therefore  not  necessarily  reliant  on  access  to  channel
and  rate  models  [14]–[16].  And,  if  the  parametrization  is
suitably chosen, they can scale to networks with large numbers
of  transceivers  [17]–[27].  In  this  paper  we  explore  a  fourth
potential  advantage  of  learned  heuristics:  The  feasibility  of
distributed implementations.
In distributed resource allocation policies transceivers have
knowledge  of  their  local  radio  environment  only  and  make
local decisions based on this information. Distributed policies
have been recognized as a necessity since the early days of
power  control  [28,  Ch.  6]  given  the  rapid  channel  changes
that  are  characteristics  of  wireless  communications.  In  their
Supported by Intel Science and Technology Center for Wireless Autonomous
Systems  and  ARL  DCIST  CRA  W9111NF-17-2-0181.  Z.  Wang  and  A.
Ribeiro  are  with  the  Department  of  Electrical  and  Systems  Engineering,
University of Pennsylvania, PA, email: {zhiyangw, aribeiro}@seas.upenn.edu.
M. Eisen is with Intel Corporation, Hillsboro, OR, email: mark.eisen@intel.com.
Preliminary results presented in [1], [2].
simplest incarnations, distributed policies map local information
to individual node decisions; see e.g, [29], [30]. In their more
involved versions, distributed policies exchange information
with  neighboring  nodes  and  base  their  decisions  on  an  aug-
mented space that includes their observations and the messages
they receive from neighbors [31].
This  evolution  from  leveraging  purely  local  information
towards leveraging information from neighboring agents can
also  be  seen  in  learned  policies.  The  development  of  data-
driven  policies  that  exploit  local  information  [32]–[36]  has
led  to  the  development  of  data-driven  policies  that  further
incorporate information from nearby agents [37]–[40]. Existing
works on decentralized resource allocation, however, largely
ignore  the  global  structure  of  the  wireless  system  beyond
nodes’ immediate neighbors. They, moreover, do not address
the inevitability of information delay and asynchrony between
devices. These environmental factors motivate a learning ap-
proach that can tolerate delays, operate without synchrony, and
leverage information beyond a node’s immediate neighborhood.
The main contribution of this paper is to develop techniques for
learning decentralized policies with these three characteristics.
Specifically,  we  develop  a  scalable  and  learning-based
approach for solving a broad class of decentralized resource
allocation  problems  in  which  a  global  network  utility  is
optimized subject to system constraints. We leverage the tools
of unsupervised learning to design localized resource policies
that  optimize  performance  and  adhere  to  given  constraints
in  realistic  decentralized  environments  subject  to  delay  in
information  exchanges  and  asynchronous  working  clocks.
In  particular,  we  propose  the  use  of  Aggregation  Graph
Neural Networks (Agg-GNNs) [41], which utilize successive
information  exchanges  between  neighboring  nodes  to  allow
devices to locally accumulate global network state information.
The  multiple  layers  of  processing  delayed  information  after
signal  aggregations  in  Agg-GNNs  allow  the  gathering  of
correlated  spatial  and  temporal  information  of  the  global
wireless network, which is also the main distinction between
general graph neural networks [41] and our Agg-GNN method.
In Agg-GNNs, graph shift operations capture the asynchronous
states of communication links and device nodes of the global
network in a manner that is invariant to permutations of the
network. Because the local policy is common among network
nodes,  the  proposed  architecture  can  be  implemented  in  a
manner that is invariant to network size and thus permitting
a  transference  to  larger  networks.  This  is  indeed  of  critical
importance in learning applications of wireless systems, where
only fixed networks of limited size may be available at the time
of training but systems may change frequently during execution.
arXiv:2107.01489v2  [eess.SP]  29 Mar 2022

## 2
We  note  the  recent  use  of  alternative  graph  neural  network
architectures in approximating distributed resource allocation
policies [22]–[24] in a stricter class of problems, disregarding
potential existence of constraints, delay, and asynchrony. The
architecture of Agg-GNN has been successfully implemented
in other scenarios, e.g. robot swarming contrl [42] while here
we consider a novel problem setting in wireless communication
networks. Different from our previous works [1] [2], we make
an extension to consider a general decentralized, asynchronous
resource allocation scenario and we further consider a more
practical correlated channel model.
The  proposed  Agg-GNN  architecture  contains  important
structural properties that allow for decentralized implementation
and  network  transference,  though  the  filter  weights  must
be  carefully  trained  to  optimize  performance  and  satisfy
constraints.  We  utilize  an  unsupervised,  model-free  method
that can optimize generic resource allocation problems subject
to  the  environmental  limitations  of  decentralized  network
architectures. Our main contributions are as follows:
## •
We  introduce  the  Aggregation  Graph  Neural  Networks
(Agg-GNNs) to parameterize a local decentralized policy
for  general  constrained  resource  allocation  problems.
The  Agg-GNN  successively  aggregates  global  network
information at each node, either through synchronous or
asynchronous communications.
•We establish the permutation equivariance of the optimal
Agg-GNN  resource  allocation  policy,  which  facilitates
transference of the learned Agg-GNN to other networks
of varying size.
•We adapt the primal-dual learning method to operate in the
an asynchronous and model-free manner for training Agg-
GNNs to solve constrained resource allocation problems
without explicit model knowledge.
•We perform  extensive numerical  analysis of  the  perfor-
mance and transference of the Agg-GNN in a classical
power allocation problem, in which we demonstrate that
superior performance of the proposed framework relative
to existing baselines.
The  rest  of  this paper  is  organized as  follows.  In  Section
II,  we  introduce  the  general  problem  formulation  of  decen-
tralized wireless resource allocation problems and address the
problem by parameterizing the policies with statistical learning
techniques.  We  further  give  some  specific  examples  in  this
formulation. In Section III, we propose the formulation of Agg-
GNN method to parameterize the policies. We investigate the
important property of permutation equivariance of Agg-GNN
with respect to the input graph structure in Section IV. Section
V gives the model-free primal-dual training method of Agg-
GNN. Section VI shows results from numerical simulations
that demonstrate the performance of our proposed Agg-GNN
can outperform existing state-of-the-art strategies, as well as
the verification of transference.
## II.  PROBLEMFORMULATION
We  consider  a  cooperative  wireless  system  containingm
transmitters andnreceivers. Each transmitteri∈{1,2,...,m}
is paired with a single receiverr(i)∈{1,2,...,n}. Multiple
transmitters  may  be  paired  with  the  same  receiver—e.g.  a
t=0102030405060
## ...
## T
## 1
Fig. 1: Illustration of multi-level time scale and asynchronous
operating times. The x-axis ticks reflect time instances in which
the  channel  state  changes.  Colored  markers  reflect  the  time
periods  in  which  three  asynchronous  nodes  update  resource
levels and send state information to neighbors. Working clocks
may differ in both periodicity and offset.
cellular uplink—or can be individually paired with a unique
receiver—e.g.  an  ad-hoc  or  device-to-device  network.  Note
that these are two generic network structures that can be used
to define other specific network scenarios. The channel state
at  discrete  time  instancet∈Zis  characterized  by  a  matrix
H(t)∈R
m×m
## +
whose element|h
ij
(t)|:= [H(t)]
ij
stands for
the channel condition between transmitteriand receiverr(j). In
addition to the channel state between a transmitter and receiver,
we additionally consider transmitter, or node, states represented
byx(t)∈R
m
, wherex
i
## (t) := [x(t)]
i
is the application state
of thei-th node at timet, e.g. the current arrival rate of traffic,
queue length, and the state of a control system in operation at
the device. We consider a fast fading environment, in which
both  the  channel  stateH(t)and  node  statex(t)randomly
vary  overt.  We  usem(H,x)to  represent  the  probability
distribution  of  the  joint  stochastic  process{H(t),x(t)}
t∈Z
## .
This distribution is assumed stationary. The fading stateH(t)
may reflect, e.g., shadowing phenomena following a log-normal
distribution, while the node statex(t)may reflect, e.g., packet
arrivals following a Poisson distribution.
In a decentralized network setting, frequent communication
overhead is required to keep all the network nodes operating
under  a  synchronous  clock  without  a  central  controller.  We
design  resource  allocation  policies  for  the  more  general
asynchronous scenarios by modeling heterogeneous working
patterns for each node. The working status of each node varies
relative  to  the  more  granular  reference  time  indext∈Z.
More specifically, we denote the set of active nodes at time
tasA(t)∈ {1,2,...,m}.  This  indicates  that  only  nodes
i∈ A(t)can  take  actions,  such  as  sending  information  to
neighboring nodes, and make decisions, such as updating its
resource allocation strategy. In Figure 1 we show an example
of  this  asynchronous  structure.  The  timeT
i
between  active
time indexes for a nodeireflects the time scale at which it
makes resource allocation decisions.
Technically, the matrixH(t)can be dense as there exists
a  measurable  channel  state  between  all  active  wireless  de-
vices.  However  in  practical  large  network  setting,  unpaired
transmitters and receivers are more likely to be too far from
each other to cause interference, which results in negligible
channel quality between them. We thus consider sparse forms
ofH(t)by  imposing  a  threshold  valueη
## 0
.  Therefore,  for  a
specific nodeiwe focus on the set of active nodes that may
cause  non-negligible  interference  to  its  signal  transmission
and  subsequently  define  the  neighborhood  of  nodeias
## N
i
(t) ={[H(t)]
ij
## ≥η
## 0
,j∈A(t)}. Furthermore, we define a

## 3
sparsifying matrix asQ(t)∈{0,1}
m×m
, with[Q(t)]
ij
## = 1if
j∈N
i
(t)and 0 otherwise. The sparsity ofQ(t)may reflect
the  channel  measurement  bandwidth  of  a  device.  We  then
consider  a  limited  channel  state  matrix
## ̃
H(t)defined  as  the
element-wise product
## ̃
H(t) :=H(t)◦Q(t).(1)
We note that this
## ̃
H(t)incorporates both current channel state
as well as the asynchronous working patterns of neighboring
nodes. Therefore it can represent actual communicating devices
at each time slot.
A receiverr(i)can also receive signals from larger neigh-
borhoods with some delay—e.g. the signal of its neighbors’
neighbors  can  be  received  after  one  additional  time  step.
Recursively, we can then define nodei’sk-hop neighborhood as
## N
k
i
## (t) :={j
## ′
## ∈N
j
(t−k+1),j∈N
k−1
i
(t)∩A(t)}. Based on
this notation, we define locally available observations at nodei
to include states that can either be observed directly or obtained
through delayed information exchanges with neighboring nodes
j∈N
i
(t). Locally available history information collected at
nodeiat timettherefore can be defined as
## H
i
## (t) :=
## K−1
## ⋃
k=0
## {
[H(t−k+ 1)]
jj
## ′
## ,[x(t−k)]
j
## ′
## |(2)
j∈N
k−1
i
## (t),j
## ′
## ∈N
k
i
## (t)
## }
## .
We limit the complexity of information exchanges in(2)by
setting  the  maximal  neighborhood  range  asKand  channel
thresholdη
## 0
, which directly influence the amount of informa-
tion contained inH
i
## (t).
Our   goal   is   to   determine   a   local   resource   allocation
policyp
i
## (H
i
(t))as  a  mapping  of  a  node’s  local  history
information  to  an  instantaneous  resource  allocation  under
some  specific  constraints  for  each  nodei.  When  each  node
is  allocated  with  resource  under  this  mapping  at  timet,
we  can  denote  all  the  decisions  together  asP(H(t)) =
## [p
## 1
## (H
## 1
## (t)),p
## 2
## (H
## 2
## (t)),...,p
m
## (H
m
(t))].  Together  with  sys-
tem  state  pair(H(t),x(t)),  a  collection  of  instantaneous
performance feedbacksf(P(H(t)),H(t),x(t))are observed.
Fast  variations  in  channel  and  node  states  indicates  that  we
need to design with respect to a long term average performance,
which can be evaluated as an expectation with respect to the
channel and node states. Therefore, we definer∈R
m
as the
expected reward under the decision setP(H)over all random
states, i.e.,
r:=E[f(P(H),H,x)]  =
## ∫
f(P(H),H,x)dm(H,x).
## (3)
Here  the  expectation  is  taken  over  both  the  current  random
statesH,xand the history state informationHas determined
by  the  probability  distributionm(H,x)of  the  stochastic
process{H(t),x(t)}
t∈Z
.  Observe  that  since  the  process  is
stationary,  the  expectation  in(3)is  independent  of  the  time
indextand for that reason we have dropped the time index.
The optimal policy is the one that maximizes a global utility
u
## 0
## :R
m
→Rwhile  satisfying  a  set  of  system  constraints
u:R
m
## →R
q
with respect to the long term rewardrin(3).
With all the notations above, the optimal resource allocation
policyP
## ∗
(H)and associated average rewardsr
## ∗
are given by:
## [P
## ∗
(H),r
## ∗
] :=  argmax
P(H),r
u
## 0
## (r)
s.t.r=E[f(P(H),H,x)],
u(r)≥0,P(H)∈P.
## (4)
The joint reward functionfis often non-convex, which makes
the solution of(4)intractable. Heuristic methods are often used
to find local stationary points of(4), e.g. [31], but necessarily
require  explicit  model  knowledge.  In  our  proposed  policy,
we  implement  a  data-driven  method  to  update  the  resource
allocation  strategy  based  on  the  observations  from  previous
policy. With no prior knowledge of the model, we can consider
this as a constrained statistical learning problem. The resource
allocation function for each nodep
i
## (H
i
)can be substituted
with  a  common  functionφ(H
i
,A),  whereφis  a  vector-
valued function family with input a shared parameterA∈R
s
## .
WithΦ(H,A) = [φ(H
## 1
,A),φ(H
## 2
,A),...,φ(H
m
,A)], the
optimization problem (4) therefore can be reformulated as
## [A
## ∗
## ,r
## ∗
] :=  argmax
## A,r
u
## 0
## (r)
s.t.r=E[f(Φ(H,A),H,x)],
u(r)≥0.
## (5)
The benefits of reformulating the problem as(5)is that the
solution set is now a variableAwith controllable dimension
s, instead of dense sets containingHandx. Furthermore, the
function is shared across all the nodes and therefore requires
the  optimization  of  only  a  single  parameterA.  This  avoids
the  need  for  learning  a  separate  policy  for  each  node  and
improves the optimization efficiency as well as permitting a
transferability of the designed policy to new network nodes.
The constraintP(H)∈ Phas been removed for this can be
easily achieved by a projection operation onφ(H
i
,A). It can
be shown, in fact, that selecting an appropriate function family,
such as Fully Connected Neural Networks (FCNNs), with a
large enough parameter dimensionscan make the problems
in(4)and(5)almost the same [36]. However, if we choose to
employ a FCNN, the dimensionsneeded would grow linearly
with  the  wireless  network  size.  Moreover,  traditional  neural
networks  are  not  suited  for  parameterizing  a  policyp
i
## (H
i
## )
for each node whose inputH
i
is of varying dimension—that
is, the amount of neighborhood information collected at each
node varies across nodes and network topologies.
In this paper, we propose to use Aggregation Graph Neural
Networks (Agg-GNNs) over random edge graphs which can
scale well and find good solutions to(5)in larger networks
with limited parameters. The constrained resource allocation
problem  considered  in  this  paper  may  capture  any  type  of
resource, such as power, time slots or frequency bands. Each
of these resource unit structures can be encoded in the neural
network architecture and therefore can be allocated with our
method.  We  proceed  to  present  some  examples  of  practical
resource allocation problems which can be written in the form
of(4)before  we  introduce  the  formulation  of  graph  neural
networks in the following section.

## 4
## Remark  1
It is customary to assume that the state variables
H(t),x(t)are independent and identically distributed (i.i.d.).
We  remove  that  assumption  here  and  allow  for  correlated
channel models. In the numerical experiments of Section VI
we adopt a Rayleigh fading model in whichh
ij
(t)is a complex
normal with zero mean, varianceσ
## 2
, and uncorrelated real and
imaginary parts. The channel’s coherence is described by an
innovation factorδ. Formally, letw
ij
(t)be an i.i.d. sequence
of complex normal random variables with meanE[w
ij
## (t)] = 0
and with real and imaginary parts that satisfyE[Re(w
ij
## (t))
## 2
## ] =
E[Im(w
ij
## (t))
## 2
## ] =σ
## 2
andE[Re(w
ij
(t))Im(w
ij
## (t))] = 0.
Then, the channelh
ij
(t)evolves according to
h
ij
## (t+ 1) =
## √
1−δ h
ij
## (t) +
## √
δ w(t+ 1).(6)
The  innovation  factorδcontrols  the  rate  of  change  of  the
channel  absolute  values|h
ij
(t)|that  form  the  entries  of  the
matrixH(t). Whenδ= 1channel realizations are i.i.d., and
whenδ= 0channel realizations are constant. Since our goal
is to design policies that take advantage of global information
(see Section III), this will play a role in observed performance.
We  expect  smallerδto  lead  to  problems  where  our  learned
policies perform better. Our numerical experiments corroborate
that this is true (see Section VI-A.).
## A.  Examples
1)  Dynamic Power Allocation in AWGN Channels:Trans-
mitters communicate with associated receivers over a shared
AWGN  channel.  The  common  objective  is  to  maximize  the
sum  of  the  channel  capacity  of  each  receiver  under  noise
and  interference.  Channel  stateHcharacterizes  the  channel
condition of each possible link while the node statextakes
no effect. The instantaneous sum rate can be written as
f
i
(P(H),H,x) = log
## 
## 
## 
## 1 +
## |h
ii
## |
## 2
p
i
## (H
i
## )
## 1 +
## ∑
j∈N
i
## |h
ij
## |
## 2
p
j
## (H
j
## )
## 
## 
## 
## (7)
The  utility  function  can  be  set  asu
## 0
## (r) =r
## T
## 1oru
## 0
## (r) =
## ∑
m
i=1
log(r
i
## )
if fairness is considered. The constraint function
can be used to set a lower boundc
min
for the sum capacity,
i.e.u(r) =r−c
min
## ≥0.
2)  Dynamic Power Allocation with User Demands:When
considering  the  data  arrival  rate  of  each  node,xcan  be
incorporated to form the utility and constraint functions as
f
i
(P(H),H,x) = log
## 
## 
## 
## 1 +
## |h
ii
## |
## 2
p
i
## (H
i
## )
## 1 +
## ∑
j∈N
i
## |h
ij
## |
## 2
p
j
## (H
j
## )
## 
## 
## 
## −x
i
## .
## (8)
Therefore,  the  common  utility  function  can  be  defined  as
u
## 0
## (r) =r
## T
## 1+x
## T
1while the constraint function is defined
asu(r) =r
## T
## 1≥0.
3)  Distributed  Random  Access:In  wireless  local  area
networks  and  cellular  systems,  transmitters  contend  to  get
the access to a common access point (AP). The is commonly
done in a distributed manner via random access. Consider a
functionqwith binary output that determines channel access
decision based on transmission powers and channel states. The
actual transmission rate for transmitteridepends upon whether
or not collisions have occurred and can be written as
f
i
## (P(H),H)
## =c
i
## (h
i
## ,p
i
## (H
i
## ))q(p
i
## (H
i
## ),h
i
## )
## ∏
j6=i
## (1−q(p
j
## (H
j
## ),h
j
## )),(9)
where the functionc
i
## (h
i
## ,p
i
## (H
i
))defines the transmission rate,
the exact form of which is determined by the physical layer.
The  utility  functionu
## 0
## (r) =r
## T
1is  set  as  the  sum  of  the
actual transmission rates. The constraint function can be set
asu(r) =r
## T
## 1≥0.
## III.  AGGREGATIONGRAPHNEURALNETWORKS
To  paramaterize  the  power  allocation  policyP(H)in  a
manner that supports distributed decision making, we consider
the  use  of  a  localized  deep  learning  architecture  called  the
Aggregation  Graph  Neural  Network  (Agg-GNN).  We  begin
by  re-contextualizing  the  wireless  state  variablesHandx
as  states  on  a  collection  of  random  time-varying  graphs.
Consider a graphG:={V,E}with nodesV:={1,2,...,m}
corresponding to themtransmitters in the wireless network and
edgesE:={(i,j)|i,j= 1,2,...,m},  where  the  weighted
edge(i,j)corresponds to the strength of the channel between
a transmitteriand receiverr(j). From here, we may reinterpret
x(t) = [x
## 1
## ;x
## 2
## ;...;x
m
](t)as a signal supported on the nodes
and the sparse channel matrix
## ̃
## H(t)
as the weighted adjacency
matrix  of  a  graphG(t).  We  note  that  this  graph  structure
considers both current channel condition and the asynchronous
activation  patterns  of  each  node.  In  graph  signal  processing
literature,  the  matrix
## ̃
H(t)is  called  a  graph  shift  operator
## (GSO) [43].
## A.  Wireless Graph Aggregation Sequence
The basis of the Agg-GNN parameterization comes from a
graph diffusion, or aggregation, operation. A graph aggregation
of the node statesx(t)can be represented with an application
of the GSO matrixH(t), i.e.,
y
## (1)
## (t) :=
## ̃
## H(t)x(t−1).(10)
Observe  that  thei-th  element  ofy
## (1)
(t)in(10)can  be
obtained  locally  at  nodeiby  a  weighted  aggregation  of
node  state  information  from  its  immediate  neighbors,  i.e.
y
## (1)
i
## (t) =
## ∑
j∈N
i
## (t)
## |h
ij
## (t)|x
j
(t−1).  The  aggregated  signal
y
## (1)
(t)can  be  further  aggregated  at  next  transmission  step
t+ 1, corresponding to another graph shift operation
## ̃
## H(t+ 1).
The  resulting  aggregated  signal  is  given  byy
## (2)
## (t+ 1) =
## ̃
## H(t+ 1)y
## (1)
## (t) =
## ̃
## H(t+ 1)
## ̃
H(t)x(t−1). AfterKsuccessive
transmissions, we can obtain a sequence of shifted graph signals
y
## (0)
## (t),y
## (1)
## (t),...,y
## (K−1)
(t), wherey
## (0)
(t) :=x(t)and the
following elements defined as
y
## (k)
## (t) :=
## ̃
## H(t)y
## (k−1)
## (t−1) =
## [
k−1
## ∏
t
## ′
## =0
## ̃
## H(t−t
## ′
## )
## ]
x(t−k).
## (11)
We  again  emphasize  that  thei-th  element  of  any  aggregate
y
## (k)
(t)can be obtained locally by nodeioverktime steps

## 5
solely through local exchanges with its immediate neighbors
j∈N
i
## (t
## ′
## )fort
## ′
∈{t−k+ 1,...,t}. Thus we consider the
local aggregation sequence held at nodeias
y
i
## (t) = [y
## (0)
i
## (t);y
## (1)
i
## (t);...;y
## (K−1)
i
## (t)].(12)
We  cally
i
(t)in(12)thewireless  aggregation  sequence
collected  by  nodei,  as  the  elements  successively  collect
information of the active node and channel state information
of  the  global  wireless  network.  Further  observe  thaty
i
## (t)
is  constructed  using  precisely  the  local  delayed  information
structureH
i
(t)defined in(2)and thus can be used as an input
to a local allocation policyφ(H
i
,A). This aggregated signal
sequence  also  reflects  the  topology  information  because  the
components of the time sequence depend on the graph structure.
Thek-th element corresponds to the aggregated information
fromk-hop neighbors. We further notice that each active node
transmits  its  aggregated  information  once  per  time  slot  as
an  overhead  message.  While  inactive  nodes  cannot  transmit
signals,  they  can  still  receive  aggregated  information  which
can be forwarded to their neighboring nodes during their next
active phase.
## B.  Graph Neural Networks
The resulting Agg-GNN resource allocation policy can be
computed by nodeifrom its local aggregation sequencey
i
## (t).
Observe that, afterK−1successive aggregations over the wire-
less network, each node obtains a local temporally structured
sequence of state information that captures the fading channel
patterns of both its immediate neighborhood and delayed fading
channel  patterns  of  the  global  network.  Given  the  temporal
structure  ofy
i
(t),  we  implement  a  standard  Convolutional
Neural Network (CNN) architecture withLlayers. Formally,
the architecture begins with a linear transformation to produce
an  intermediate  output,  which  is  followed  by  a  pointwise
nonlinear  function.  By  applying  this  procedure  recursively,
for nodeiat thel-th layer we can get
y
il
## =σ
l
## [v
il
## ] =σ
l
## [A
l
y
i(l−1)
## ].(13)
Consider multiple features per layer, the output of thel−1-th
layer  can  be  written  as  a  combination  of  feature  sequences:
y
i(l−1)
## := [y
## 1
i(l−1)
## ;...;y
## F
l−1
i(l−1)
],  whereF
l−1
represents  the
number  of  features  in  thel−1-th  layer.  Likewise,  the
intermediate   output   of   thel-th   layer   can   be   written   as
v
il
## := [v
## 1
il
## ;...;v
## F
l
il
## ]. Letα
fg
l
## := [[α
fg
l
## ]
## 1
## ;...; [α
fg
l
## ]
## K
l
]be the
coefficients of aK
l
-tap linear filter which is used to process
theg-th feature ofl−1-th layer to produce featurev
fg
il
with
convolution. This can be explicitly written as
## [v
fg
il
## ]
n
## = [α
fg
l
## ∗y
g
i(l−1)
## ]
n
## =
## K
l
## ∑
k=1
## [α
fg
l
## ]
k
## [y
g
i(l−1)
## ]
n−k
## .(14)
Thel-th layer therefore producesF
l−1
## ×F
l
featuresv
fg
il
with
the  same  size  as  the  input.  By  aggregating  all  features  and
passing through a pointwise nonlinearity functionσ, thel-th
Algorithm  1Resource Allocation at Nodei
1:fort∈Zdo
2:ifNodeiis active,i∈A(t)then
3:Observe node statex
i
(t)and sety
## (0)
i
## (t) =x
i
## (t).
4:Nodeitransmits  sequence{y
## (k)
i
## (t−1)}
## K−2
k=0
to
transmitterj∈N
i
## (t).
5:Nodeiforms aggregation sequencey
i
(t)based on
information from its active neighbors.
## 6:
Nodeiupdates resource levelp
i
(t) =φ(H
i
(t),A) =
y
iL
## (t).
## 7:else
## 8:
Nodeireceives information from its active neighbors
and forms aggregation sequencey
i
## (t).
9:Nodeikeeps resource levelp
i
## (t) =p
i
## (t−1).
10:end if
11:end for
layer final output is
y
il
## =σ
l
## [v
f
il
## ] =σ
l
## 
## 
## F
l−1
## ∑
g=1
v
fg
il
## 
## 
## =σ
l
## 
## 
## F
l−1
## ∑
g=1
α
fg
l
## ∗y
g
i(l−1)
## 
## 
## .
## (15)
At the first layer, we can rewrite the output features from input
on nodeito show the involvement of graph structure as
## [y
fg
i1
## ]
n
## =
σ
## 1
## [
## K
## 1
## ∑
k=1
## [α
fg
## 1
## ]
k
## [
n−k−1
## ∏
m=0
## ̃
## H(t−m)x(t−n+k)
## ]
i
## ]
## .(16)
The filter parameters are shared across all the nodes. Grouping
all the parameters, we can get a filter tensor asA={α
fg
l
## }
l,f,g
## .
Therefore, the operator can be defined as
φ(H
i
(t),A) =y
iL
## (t).(17)
The output can be seen as the decentralized resource allocation
action at nodeiat timet. Functionφhere is shared across all
the nodes with the same filter tensorA, which means we train
a common GNN for all nodes other than a node-wise allocation
function. Each node input its own local information sequence
and get their corresponding resource allocation strategy. This
generality also leads to the transferability of our trained GNN,
which will be discussed in the following section. The detailed
operation of this resource allocation process for each node is
given in Algorithm 1. During the training phase, Algorithm 1
is implemented at each node to give performance feedbacks
when updating parameters in Agg-GNN.
Remark  2Observe  that  the  formation  of  the  aggregation
sequence in Algorithm 1 requires nodes exchange both channel
state informationh
ij
(t)and node state informationx
i
## (t)with
neighboring devices a total ofKtimes. We emphasize that,
while a total ofKexchanges are performed, only one exchange
is  needed  per  time  instancet,  thus  rendering  no  additional
overhead relative to decentralized methods with only single-
hop neighborhood exchanges [31]. Moreover, the number of
exchanges can be controlled via the channel thresholdη
## 0
that

## 6
i
j
## 1
j
## 2
j
## 3
j
## 4
k
## 1
k
## 2
i
j
## 1
j
## 2
j
## 3
j
## 4
h
ij
## 1
## (t)x
j
## 1
## (t−1)
h
ij
## 2
## (t)x
j
## 2
## (t−1)
h
ij
## 3
## (t)x
j
## 3
## (t−1)
i
j
## 1
j
## 2
j
## 3
j
## 4
k
## 1
k
## 2
h
j
## 3
k
## 1
## (t−1)x
k
## 1
## (t−2)
h
j
## 3
k
## 2
## (t−1)x
k
## 2
## (t−2)
Fig. 2: An example network at timetis shown with gray nodes inactive and blue nodes active (left). Nodeicollects information
from 1-hop neighbors (middle) and 2-hop neighbors (right). At timet, the neighbors of nodei, which are close enough toi
and also active, send directly their delayed node information{x
j
## 1
## (t−1),x
j
## 2
## (t−1),x
j
## 3
(t−1)}to nodeiwhich formy
## (1)
i
## (t).
The signaly
## (1)
j
## 3
(t−1)sent from nodej
## 3
to nodeiis actually formed by delayed information{x
k
## 1
## (t−2),x
k
## 2
## (t−2)}from
nodei’s 2-hop neighborsk
## 1
andk
## 2
, which may be inactive at timet.
sets the sparsity of the graph.
## IV.  PERMUTATIONEQUIVARIANCE
The Agg-GNN architecture detailed in(14)-(17)is advan-
tageous  for  decentralized  resource  allocation  not  only  in  its
distributed inference capabilities, but perhaps just as critically
in its adherence to an essential property of wireless networks.
In particular, general GNN architectures are known to maintain
anequivariance to permutationsof the underlying graph [41].
This property is indeed critical for autonomous decision making
policies in wireless networks, which are inherently dynamic in
their underlying topology. Given that learning is typically done
in a fixed environment or network, a notion oftransference
is needed for practical implementation in which the learned
policy must maintain strong performance even as the network
reconfigures over time.
In  this  section,  we  verify  the  permutation  equivariance
property of the Agg-GNN architecture with both synchronous
and asynchronous aggregation sequences. Moreover, we demon-
strate  the  same  permutation  equivariance  property  for  the
general decentralized resource allocation problem in(4)and
establish an optimality of an Agg-GNN policy across permuta-
tions of the wireless network, thus facilitating transference of
the proposed resource allocation policy across varying network
topologies of similar density.
To study the permutation equivariance in wireless networks,
recall that the graphHtogether with input signalxare drawn
randomly  from  a  joint  distributionm(H,x)and  the  output
is  written  as(17).  Consider  that  as  the  underlying  network
changes in topology, the joint stochastic process distribution
is  then  given  by  a  transformed  distributionˆm(
## ˆ
## H,
## ˆ
x)of  the
stochastic  process{
## ˆ
## H(t),
## ˆ
x(t)}
t∈Z
,  which  is  also  assumed
stationary. With a similar way to(2), the history information
## ˆ
Hcan be formulated as
## ˆ
## H
i
## (t) :=
## K−1
## ⋃
k=0
## {
## [
## ˆ
## H(t−k+ 1)]
jj
## ′
## ,[
## ˆ
x(t−k)]
j
## ′
## |(18)
j∈
## ˆ
## N
k−1
i
## (t),j
## ′
## ∈
## ˆ
## N
k
i
## (t)
## }
## ,
where the neighboring set can be defined similarly as
## ˆ
## N
i
## (t) =
## {[
## ˆ
## H(t)]
ij
## ≥η
## 0
## ,j∈ A(t)}
and
## ˆ
## N
k
i
## (t) :={j
## ′
## ∈
## ˆ
## N
j
## (t−k+
## 1),j∈
## ˆ
## N
k−1
i
(t)∩A(t)}.
For wireless network transformations we focus on the case
of  network  permutations.  In  particular,  we  define  a  set  of
permutation  matrices  of  dimensionmas  the  set  of  binary
matrices defined as
ψ={Π∈{0,1}
m×m
## :Π1=1,Π
## T
## 1=1}.(19)
Applying a permutation matrixΠ∈ψto a signalxasΠ
## T
x
indicates a reordering of elements in the vector. Likewise an
application to matrixHasΠ
## T
HΠindicates a corresponding
reordering  of  columns  and  rows.  In  the  setting  of  wireless
networks, this can be interpreted as the permutation of locations
or labels of the transmitters and paired receivers.
As  in  Section  II  we  import  a  function  setΦ(H,A)with
lower dimensional parameters. We first prove that the outputs
of the same filter tensor is permutation equivariant, which can
be stated as follows.
## Proposition  1
Consider graphsHand
## ˆ
Htogether with signals
xand
## ˆ
x,  we  have
## ˆ
## H=Π
## T
HΠand
## ˆ
x=Π
## T
xfor  some
permutation  matrixΠ.  The  sparsifying  matrixQis  also
permuted accordingly, which can be written as
## ˆ
## Q=Π
## T
## QΠ.
The output of the Agg-GNN with filterAto the pairs(H,x)
and(
## ˆ
## H,
## ˆ
x)are such that:
## Φ(
## ˆ
## H,A) =Π
## T
## Φ(H,A).(20)
This proposition states the inherent permutation equarvari-
ance property of the Agg-GNN due to the equivariant manner
in which the aggregation sequence is formed and the resulting
convolution structure. These results imply that an appropriately
permuted output is obtained from a permuted input.
This permutation equivariance is not only a valuable structure
for the parametrization to hold, but is moreover a fundamental
property  of  the  wireless  resource  allocation  problem  itself.
We  may  then  study  the  effect  that  a  permutation  brings  to
the  optimal  resource  allocation  problem.  In  order  to  do  so,
we first state the following assumptions thatu
## 0
andu(r)are

## 7
permutation invariant whilefis permutation equivariant, which
can be written explicitly as follows.
Assumption  1The utility functionu
## 0
and constraint function
u(r)are  permutation  invariant,  while  reward  functionfis
permutation equivariant, i.e.∀Π∈ψ,
u
## 0
## (Π
## T
r) =u
## 0
## (r)(21)
u(r)≥0↔u(Π
## T
r)≥0(22)
f(
## ˆ
## P,
## ˆ
## H,
## ˆ
x) =Π
## T
f(P,H,x),(23)
where
## ˆ
## H=Π
## T
## HΠ
and
## ˆ
x=Π
## T
xare  channel  state  and
node  state  permutations  respectively,  while
## ˆ
## P=Π
## T
## P
is  a
resource allocation permutation.
The above assumption means that if the nodes in the network
are  reordered,  the  utility  function  stays  the  same  and  the
constraint  functions  are  all  satisfied  as  well.  This  can  be
realized by carefully designingu
## 0
andu, but still holds for
many  common  cases  of  utilities  and  constraints.  Moreover,
the reward function is reordered accordingly to the permuted
nodes—a  property  held  for  common  reward  functions,  e.g.,
link capacity. We note that the examples given in SectionII-A
all satisfy this assumption.
Under this assumption, we may establish that the optimal,
unparameterized, resource allocation strategy of problem(4)
is  also  permutation  equivariant.  We  state  this  result  in  the
following proposition from [19].
Proposition  2Consider the wireless resource allocation prob-
lem in(4)for a wireless network given by the state distribution
m(H,x),  where  respective  functions  satisfy  Assumption  1.
Further consider a wireless network permuted by some matrix
Π∈ψ,  given  by  the  probability  distributionˆm(
## ˆ
## H,
## ˆ
x)of
the stochastic process{
## ˆ
## H(t),
## ˆ
x(t)}
t∈Z
, where
## ˆ
## H=Π
## T
## HΠ,
## ˆ
x=Π
## T
x, and
## ˆm(
## ˆ
## H,
## ˆ
x) = ˆm(Π
## T
## HΠ,Π
## T
x) =m(H,x).(24)
Further assume there exists a policy that is equivariant toΠ,
i.e.
## ˆ
## P(
## ˆ
## H) =Π
## T
## P(H).(25)
Then, the optimal resource allocation policyP
## ∗
(H)is permu-
tation equivariant, and thus satisfies:
u
## 0
## (
## ˆ
r) =u
## 0
## (r),u(
## ˆ
r)≥0↔u(r)≥0.(26)
## P
## ∗
## (
## ˆ
## H) =Π
## T
## P
## ∗
## (H).(27)
From the above proposition, we can see that the resource
allocation  strategy  follows  the  permutation  of  nodes  in  the
network, which is consistent with the intuition of how resource
allocation should adapt to structural changes in the network.
With  the  propositions  brought  out  above,  we  can  state  the
theorem from [19] as follows.
## Theorem  1
Consider the wireless resource allocation problem
in(5)for  a  wireless  network  given  by  the  state  distribution
m(H,x), where respective functions satisfy Assumption 1 and
the  parametrization  is  given  by  an  Agg-GNN  as  defined  in
(17). Further consider a wireless network permuted by some
matrixΠ∈ψ, given by a state distributionˆm(
## ˆ
## H,
## ˆ
x), where
## ˆ
## H=Π
## T
## HΠ,
## ˆ
x=Π
## T
x, and
## ˆm(
## ˆ
## H,
## ˆ
x) = ˆm(Π
## T
## HΠ,Π
## T
x) =m(H,x).(28)
Then,  the  solutions  for(5)A
## ∗
and
## ˆ
## A
## ∗
underˆm(
## ˆ
## H,
## ˆ
x)and
m(H,x)respectively satisfy
## ˆ
## A
## ∗
## =A
## ∗
## .(29)
Theorem 1 states that if two networks are permutations of
each other, they have the same optimal Agg-GNNs. Thus, an
Agg-GNN trained on a network with state distributionm(H,x)
can  be  transferred  to  one  with  state  distributionˆm(
## ˆ
## H,
## ˆ
x)
without  loss  of  optimality.  While  the  graph
## ˆ
Hand  signal
## ˆ
xthat compose the history information set
## ˆ
Hare different as
they follow another distribution, the implemented filter tensor
Akeeps the same. We call thistransferabilityof the trained
Agg-GNN. It is important to state this theorem as large scale
networks can be seen as permutations of each other. This notion
of transference is further explored numerically in Section VI.
## V.  PRIMAL-DUALTRAINING
The  optimal  Agg-GNN  for  allocating  resources  in  the
wireless network is specified by the optimal filter tensorA
## ∗
given in(5). To solve the constrained optimization problem, we
convert the constrained form in(5)to the so-called Lagrangian
function, i.e.,
L(A,r,λ,μ) =u
## 0
## (r)+
λ
## T
[E[f(Φ(H,A),H,x)]−r] +μ
## T
u(r),(30)
whereλ,μ≥0are introduced as the dual variables that penal-
ize constraint violation in(30). The resulting dual optimization
problem of(5)consists of maximizing and minimizingLwith
respect to the primal and dual variables, respectively, i.e.,
## [
## ˆ
## A
## ∗
## ,
## ˆ
r
## ∗
## ,λ
## ∗
## ,μ
## ∗
] = min
λ,μ≥0
max
## A,r
L(A,r,λ,μ).(31)
Observe in(31)that the optimal filter tensor of the dual problem
## ˆ
## A
## ∗
and associated expected rewards
## ˆ
r
## ∗
are found as the saddle
point  of  the  Lagrangian  function  with  dual  variablesλand
μ.  For  sufficiently  dense  parametrizations  it  can  be  shown
that dual-optimal filter tensor is close to that of the original
constrained problem in (5) [16].
The primal-dual method often employed is to alternatively
update  primal  and  dual  variables  with  gradient  ascent  and
descent respectively. Letτdenote an iteration index and >0
as the step-size. Due to the asynchronous activation patterns
of nodes, inactive nodes cannot utilize the current parameter
tensorA(τ). The centralized learner keeps and updatesA(τ),
while we further define the local copy at nodeiasA
i
## (τ). We
store all the local copies together asA(τ) :={A
i
## (τ)}
m
i=1
## . The
local copies are expressed are:
## A
i
## (τ) :=
## {
A(τ)ifi∈A(τ),
## A
i
(τ−1)ifi /∈A(τ).
## (32)

## 8
The primal updates are obtained by gradient ascent updates
on the Lagrangian function,
r(τ+ 1) =r(τ) +[∇
r
u
## 0
## (r(τ)) +∇
r
u(r(τ))μ(τ)−λ(τ)],
## (33)
A(τ+ 1) =A(τ) +[∇
## A
E[f(Φ(H,A),H,x)]]λ(τ).
## (34)
Likewise,  the  dual  variables  are  updated  by  performing
gradient descent iterations on the Lagrangian function,
μ(τ+ 1) = [μ(τ)−u(r(τ))]
## +
## ,(35)
λ(τ+ 1) =λ(τ)−[E[f(Φ(H,A),H,x)]−r(τ)].(36)
As  we  can  notice,(34)and(36)cannot  be  computed
without explicit knowledge of distributionm(H,x). This can be
resolved by using stochastic updates by sampling a realization
(H(τ),x(τ))and update according to:
A(τ+ 1) =A(τ)+
## [∇
## A
f(Φ(H(τ),A(τ)),H(τ),x(τ))]λ(τ),(37)
λ(τ+ 1) =λ(τ)−[f(Φ(H(τ),A(τ)),H(τ),x(τ))−r(τ)].
## (38)
To   implement(38),   we   can   use   the   observed   outcome
f(Φ(H(τ),A(τ)),H(τ),x(τ))directly  without  the  need  to
know the explicit model of functionf. However, for(37)we
need  the  gradient  offwhich  cannot  be  observed  from  the
system. We mimic the randomized policies employed in policy
gradient methods [44] and seeΦ(H,A)as a random variable
with probability distributionΨ(H,A). The gradient therefore
can be rewritten as
## ∇
## A
## E
## Φ
[f(Φ(H,A),H,x)] =
## E
## Φ
## [
f(Φ(H,A),H,x)∇
## A
logΨ(H,A)
## T
## ]
## .(39)
The unknown gradient offis replaced with the expectation
of  the  gradient  ofΨ,  which  can  be  set  by  assuming  a
common distributionΨ(H,A). With this gradient estimation
implemented,Acan be updated as
A(τ+ 1) =A(τ)+[f(Φ(H(τ),A(τ)),H(τ),x(τ))
## ∇
## A
logΨ(H(τ),A(τ))
## T
λ(τ)].(40)
The detailed algorithm for the primal-dual training of the
Agg-GNN  is  shown  in  Algorithm  2.  In  Step  2,  each  node
generates its own local sequence following Algorithm 1. To-
gether with current states, each node can compute the allocation
strategy and probe the systemf(Φ(H(τ),A(τ)),H(τ),x(τ)).
In Step 4, the primal-dual gradient updates are performed. The
process is repeated until convergence.
## Remark  3
We  note  here  that  the  training  of  the  allocation
function is done jointly at all nodes, which means that only
the data known by all the nodes are used to train the network.
All  the  nodes  are  working  collaboratively  to  maximize  the
same  global  objective  and  in  the  mean  time  sharing  the
network parameters. The execution of the allocation strategy is
decentralized at each node in the meanwhile. This framework
is often employed in many existing works due to its benefits
for resource cost and stability. The decision of each node is
still different due to different aggregation input sequence on
each node.
Remark  4We stress that the time index used in the primal-
dual  training  processτdoes  not  need  to  be  the  same  as
the execution time indext. That is, the training process can
be  performed  offline  using  any  sequence  of  state  samples
from previous experience or previously collected and stored
information. We use the separate indicesτandtto emphasize
this difference in time.
Algorithm  2Primal-Dual Training Method
1:forτ∈Zdo
## 2:
Transmitters generate aggregation sequence and decide
their  resource  levelsΦ(H(τ),A(τ))w.  Alg.  1  based
on current channel states and parameter set.
3:Observe rate feedbackf(Φ(H(τ),A(τ)),H(τ),x(τ))
4:Update primal and dual variables as (33)-(36)
r(τ) +[∇
r
u
## 0
## (r(τ)) +∇
r
u(r(τ))μ(τ)−λ(τ)],
## [μ(τ)−u(r(τ))]
## +
## ,
λ(τ)−[f(Φ(H(τ),A(τ)),H(τ),x(τ))−r(τ)],
A(τ) +[f(Φ(H(τ),A(τ)),H(τ),x(τ))
## ∇
## A
logΨ(H(τ),A(τ))
## T
λ(τ)]
5:end for
## VI.  NUMERICALEXPERIMENTS
In  this  section,  we  provide  a  numerical  study  of  the
performance  of  the  proposed  Agg-GNN  parametrization  for
decentralized  power  control  problem  amongmtransmitters
over  an  AWGN  channel  with  interference  as  presented  in
SectionII-A1. With utility function set as the sum-rate capacity,
constraint  function  can  be  set  as  the  maximum  total  power
budgetP
max
. The complete problem can be formulated as
r
## ∗
= max
p
m
## ∑
i=1
r
i
## (41)
s.t.r=E
## 
## 
## 
log
## 
## 
## 
## 1 +
## |h
ii
## (t)|
## 2
p
i
## (H
i
## (t))
## 1 +
## ∑
j∈N
it
## |h
ij
## (t)|
## 2
p
j
## (H
j
## (t))
## 
## 
## 
## 
## 
## 
## ,
## E[1
## T
p]≤P
max
,  p
i
## (H
i
## (t))∈{0,p
## 0
## }.
The  Agg-GNN  is  trained  in  a  model-free  manner  using  the
primal-dual policy gradient method presented in Algorithm 2
in a variety of representative wireless network scenarios. In all
cases, we verify its performance by comparing against a set
of both model-based and model-free baseline power allocation
methods.
A.  Synchronous setting
We begin by studying the wireless ad-hoc networks where
each  transmitter  has  a  unique  receiver,  i.e.m=n,  and

## 9
assume that nodes operate on synchronous clocks, i.e.A(t)≡
## {1,...,m}
.  To  construct  this  network,  we  first  dropm
transmitters  randomly  uniformly  within  the  range  ofa
i
## ∈
## [−m,m]
## 2
,i= 1,2...,m.  Each  paired  receiver  is  located
randomly  withinb
i
## ∈[a
i
## −m/4,a
i
## +m/4]
## 2
.  The  fading
channel state is composed of a large-scale pathloss gain and a
random fast fading gain, which can be written ash
ij
## =h
l
ij
h
f
ij
## ,
h
l
ij
## =‖a
i
## −b
j
## ‖
## −2.2
, the real and imaginary part at initial time
ish
fr
ij
## (0),h
fi
ij
(0)∼N(0,1)as(6)indicates. The relativity of
channel coefficients is measured byδwhich is set as0.3in
this scenario.
By  employing  the  algorithm  we  present  in  Algorithm  2,
we train an Agg-GNN withL= 10hidden layers, each with
## F
l
= 1filter  with  lengthK
l
= 10and  a  standard  ReLu
nonlinear activation function, i.e.σ(y) = [y]
## +
. The final layer
normalizes the outputs through a sigmoid function. The number
of total parameters trained therefore is 100 which is invariant
to the size of wireless networks. We compare our algorithm
with three existing heuristic methods for solving the problem
stated in (41):
•WMMSE [31] in a distributed setting with fixed number
of iterations per allocation decision. This is amodel-based
approach that assumes knowledge of the capacity function
in (41),
•Equal power allocation, i.e. assignP
max
/mto all trans-
mitters,
## •
Random full power allocation, i.e. each transmitter trans-
mits with full powerp
## 0
with probabilityP
max
## /(p
## 0
m).
In [31], the information exchange complexity is controlled by
setting a maximum number of iterations in the algorithm. Simi-
larly, in our algorithm Agg-GNN, the complexity of information
exchanges is measured by the maximal neighborhood range. To
compare these two distributed algorithms, we set the number of
iterations and maximal hop size as the same. Finally, we also
compare  with  the  existing  Selection  Graph  Neural  Network
method [19], which we stress is acentralizedimplementation.
The network is set withL= 10hidden layers, each withF
l
## = 1
graph filter of lengthK
l
= 10. The centralized GNN is trained
in the same model-free manner as used for the Agg-GNN.
In Figure 3 we show the performance through the learning
process of the above mentioned algorithms under a medium
scale network system withm= 25transmitter-receiver pairs. It
can be seen that Agg-GNN outperforms all decentralized meth-
ods while almost matching the performance of the centralized
Sel-GNN  method. The  primal-dual  training process  of  Agg-
GNN converges slower than that of Sel-GNN due to limited
local  information.  While  the  Agg-GNN  performance  gain
over WMMSE is small, the performance gain is nonetheless
achieved  in  a  model-free  manner.  In  Figure  4  we  show  the
same comparison with a larger network setting withm= 50
pairs. Here, the Agg-GNN matches the performance of the Sel-
GNN and significantly outperforms all decentralized baseline
methods. These results suggest a greater opportunity for gain
over  existing  heuristics  in  larger  network  scenarios.  To  be
sure of constraints satisfaction, we further check the constraint
violation  during  the  primal-dual  training  process  for  these
two scenarios of Agg-GNN. The result is shown in Figure 5,
demonstrating proper satisfaction in both network scenarios.
## 0500010000    15000    20000    25000    30000    35000    40000
## 0
## 0.5
## 1
## 1.5
## 2
## 2.5
## 3
## 3.5
## 4
## 4.5
Fig. 3: Performance comparison during training for 25 nodes
with 5 hops.
## 0500010000150002000025000300003500040000
## 0
## 0.5
## 1
## 1.5
## 2
## 2.5
## 3
## 3.5
Fig. 4: Performance comparison during training for 50 nodes
with 6 hops.
Next, we study the performance of Agg-GNN with differ-
ent  values  of  maximal  neighborhood  range  under  different
coherence time settings. Figure 6 shows the final performance
of  Agg-GNN  with  respect  to  the  length  of  aggregation,  i.e.
K. We can see that the performance would converge after a
certain aggregation length, which indicates only finite number
of  information  exchanges  are  needed  for  a  large  network.
This value tends to indicate the diameter of the network. The
coherence  time  can  be  reflected  byδin  the  channel  model
(6). Asδgets smaller, the correlation between each time step
becomes stronger. Aggregation information of the same length
therefore helps more to make current decision. As is shown in
Figure 6, the performance increases asδgets smaller and there
is greater correlation in delayed channel state information—see
Remark 1. The relative sum of capacity indicates the ratio of the
sum of capacity achieved by Agg-GNN to that of WMMSE so
as to normalize the difference caused by the change of channel
distributions.

## 10
## 0500010000150002000025000300003500040000
## -50
## -40
## -30
## -20
## -10
## 0
## 10
## 20
## 30
## 40
## 50
Fig. 5: Constraint violation of Agg-GNN during the learning
process for 25 nodes and 50 nodes ad-hoc networks.
## 23456789
## 0.95
## 1
## 1.05
## 1.1
## 1.15
## 1.2
## 1.25
Fig. 6: Performance comparison of different hop sizes for 25
nodes ad-hoc networks.
B.  Asynchronous setting
We  next  evaluate  the  performance  of  the  Agg-GNN  and
primal-dual learning method for decentralized resource alloca-
tion under the asynchronous setting. We model this asynchrony
of  working  and  sleeping  patterns  of  different  transmitters
by  considering  a  collection  ofN
act
active  subsets  denoted
as{A
i
## }
## N
act
i=1
,  whereA
i
⊆ {1,2,...,m}for  alli.  In  our
simulations such subsets are generated randomly. At each time
t, we randomly draw a set of active nodesA(t)∈{A
i
## }
## N
act
i=1
## .
Under the asynchronous setting, we demonstrate the perfor-
mance of the Agg-GNN relative to baseline methods during
the  primal-dual  training  process  in  Figure  7  for  50  nodes
setting. We set the number of active nodes at each time step
to be a Poisson distributed random variable withλ= 25. To
be consistent with the comparison, here the Equal, Random
and WMMSE algorithms are set to update resource allocation
actions  everym/λ= 2time  slots.  Observe  that,  while  the
performance degrades relative to the synchronous setting, the
## 0500010000    15000    20000    25000    30000    35000    40000
## 0
## 0.5
## 1
## 1.5
## 2
## 2.5
## 3
Fig.  7:  Performance  comparison  for  50  nodes  in  an  asyn-
chronous setting.
Agg-GNN  still  either  meets  or  exceeds  the  performance  of
the  non-GNN  baseline  methods.  It  can  further  be  observed
that,  due  to  the  additional  noise  in  random  wake  patterns,
there  is  greater  oscillation  in  the  convergence  curves  in  the
asynchronous setting.
## C.  Transference
In this section we study the transference of the learned graph
neural network by training the Agg-GNN in a fixed wireless
network  and  observing  the  performance  on  new  randomly
drawn networks of the same or increasing size. As we have
presented in Theorem 1, an Agg-GNN remains optimal across
permutations of a wireless network. Thus, we may expect that
an Agg-GNN trained to exhibit strong performance on a single
network should exhibit strong performance on new networks,
given that they are close to the original network up to some
permutations. Here we investigate the transference capabilities
on the randomly drawn networks with equal size and density as
shown in Figure 8 and Figure 9 for networks of sizem= 25
andm= 50respectively. The histograms show the empirical
distribution of sum-of-rate achieved under randomly generated
networks. We can see from the results that the learned Agg-
GNN performs well on another network, as suggested by the
permutation equivariance of the policy.
Another form of transference that is critical for the imple-
mentation of learning models in large scale wireless networks
is  a  transferenceacross  scale,  by  which  the  performance
of  an  Agg-GNN  is  evaluated  in  new  networks  with  fixed
density but varying increasing size. In other words, we train
a  neural  network  on  a  network  withmnodes  and  evaluate
on  a  network  withm
## ′
nodes.  Recall  that  the  Agg-GNN  is
fully specified by the filter tensorA, which acts directly on
the aggregation sequence and can therefore be implemented
directly  on  networks  (i.e.  graphs)  of  any  size.  To  keep  the
network density fixed, we drop the transmitters randomly at
a
i
## ∈[−
## √
mm
## ′
## ,
## √
mm
## ′
## ]
## 2
and  its  correspondent  receiver  at
b
i
## ∈[a
i
## −m/4,a
i
## +m/4]
## 2
. We explore the performance of
the  learned  Agg-GNN  in  networks  of  increasing  size.  Agg-
GNNs are trained on networks of sizem= 25andm= 50
respectively,  and  the  performances  are  shown  in  Figure  10

## 11
Fig.  8:  Performance  comparison  in  other  randomly  drawn
networks of equal size withm= 25.
Fig.  9:  Performance  comparison  in  other  randomly  drawn
networks of equal size withm= 50.
and Figure 11 in randomly drawn networks of increasingm
## ′
relative to heuristic baselines. It can be observed that even with
the network size increasing, the original Agg-GNN with a fixed
number of trained parameters continues to outperform other
heuristic  methods.  This  indicates  that  Agg-GNNs  are  more
efficient  in  parameter  size  than  traditional  neural  networks
due to the structural properties imposed in the architecture as
we have discussed in Section II. The demonstrated capability
of  transferring  across  scale  suggests  that,  while  fully  large
scale  wireless  networks  may  be  difficult  to  access  during
the  training  process,  it  is  sufficient  to  train  an  Agg-GNN
on  a  representative  smaller  network  given  their  permutation
equivariance and stability properties.
D.  Multi-cell interference network
Lastly, we consider the cellular network scenario wheren
base stations servemcellular users which are distributed evenly
## 50100150200250300
## 2
## 2.5
## 3
## 3.5
## 4
## 4.5
Fig.  10:  Performance  comparison  in  larger  randomly  drawn
networks of equal density withm= 25.
## 50100150200250300
## 1.6
## 1.8
## 2
## 2.2
## 2.4
## 2.6
## 2.8
## 3
## 3.2
## 3.4
Fig.  11:  Performance  comparison  in  larger  randomly  drawn
networks of equal density withm= 50.
around the correspondent base station. In Figure 12, we show
the performance of Agg-GNN compared with other methods
during the training process on a network ofn= 5cells and
m= 50users.  We  can  see  that  Agg-GNN  still  outperforms
other methods in this large and practical network setting. In
Figure 13, performance are compared with different values of
maximal neighborhood range. We can see that the performance
also  converges  after  a  certain  length.  With  more  channels
involved  in  this  cellular  setting,  the  minimum  number  of
information exchanges is also larger compared to the previous
adhoc setting.
## VII.  CONCLUSION
We consider the problem of decentralized resource alloca-
tions  in  wireless  networks.  By  parameterizing  the  resource
allocation  function,  we  can  train  a  graph  neural  network
with primal-dual model-free learning method. Each node can
get locally aggregated information from its active neighbors

## 12
## 0500010000150002000025000300003500040000
## 0
## 0.5
## 1
## 1.5
## 2
## 2.5
## 3
## 3.5
Fig. 12: Performance comparison during training for 5 BS and
50 Users. (Hop size=8).
## 56789    10   11   12   13   14   15   16
## 2.85
## 2.9
## 2.95
## 3
## 3.05
Fig. 13: Performance comparison of different hop sizes for 50
users in cellular setting.
with some delay, which incorporates the underlying network
structure  of  the  system.  We  consider  both  synchronous  and
asynchronous settings by involving heterogeneous working pat-
terns for each node. We propose a policy based on Aggregation
Graph Neural Networks, whose dimension does not scale with
network size and can be implemented over the air. We further
prove  the  algorithm  preserves  the  permutation  equivariance
with  respect  to  the  network  structure.  We  verify  our  results
with  a  series  of  numerical  simulation  results  demonstrating
strong performance and transference.
## APPENDIXA
## PROOF OFPROPOSITION1
Proof.We first begin with the simple version omitting the
time  stamps  and  a  constantHmatrix.  We  look  at  the  layer
l= 1and  take  the  input
## ˆ
y
i0
## = [[
## ˆ
x]
i
## ,[
## ˆ
## H
## ˆ
x]
i
## ,...,[
## ˆ
## H
## K−1
## ˆ
x]
i
## ].
At nodei, the output of the first layer is given by:
## ˆ
y
i1
## =σ
## 1
## [α
## 1
## ∗
## ˆ
y
i0
## ]
## =σ
## 1
## [α
## 1
## ∗[[
## ˆ
x]
i
## ; [
## ˆ
## H
## ˆ
x]
i
## ;...[
## ˆ
## H
## K−1
## ˆ
x]
i
## ]].
First we realize that for a generalk, we have:
## ˆ
## H
k
## =Π
## T
## HΠΠ
## T
## HΠ...Π
## T
## HΠ=Π
## T
## H
k
## Π,
due to the fact thatΠΠ
## T
=I. By inserting the definition of
## ˆ
x, we can get
## ˆ
y
i1
## =σ
## 1
## [α
## 1
## ∗[[Π
## T
x]
i
## ; [Π
## T
## Hx]
i
## ;...[Π
## T
## H
## K−1
x]
i
## ]]
## =σ
## 1
## [α
## 1
## ∗[Π
## T
## Y]
i
## ] =σ
## 1
## [[α
## 1
## ∗(Π
## T
## Y)]
i
## ],
whereY(t)stands for a matrix representation of the sequences
of signals:
## Y(t) := [y
## (0)
## (t),y
## (1)
## (t),...,y
## (K−1)
## (t)].(42)
As the convolution and matrix permutation are linear operations,
we can get:
## ˆ
y
i1
## =σ
## 1
## [[Π
## T
## (α
## 1
## ∗Y)]
i
## ] =σ
## 1
## [Π
## T
## [α
## 1
## ∗Y]
i
## ]
## =Π
## T
σ
## 1
## [α
## 1
## ∗y
i0
## ] =Π
## T
y
i1
## ,(43)
wherey
i1
is  the  output  of  the  first  layer  under  unpermuted
inputs.(43)is derived based on the pairwise operationσ. As
we  have  shown  the  output  of  a  single  layer  is  permutation
equivalent to its input, it can be concluded that the output of
layersl= 2,3,...,Lis also permutation equivalent.
Moreover,  the  exponent  of  the  constantHmatrix  can  be
replaced with a product sequence of time varyingH(t)matrix
with the equalities still hold, i.e.
k−1
## ∏
i=1
## ˆ
## H(t−i)
## ˆ
x(t−k) =Π
## T
k−1
## ∏
i=1
## H(t−i)x(t−k).(44)
In  addition,  the  input  history  information  we  consider  is
actually  a  limited  channel  matrix  represented  by(1).  With
## ˆ
## Q=Π
## T
QΠ, it can be derived that:
## ˆ
## H(t)◦
## ˆ
Q(t) =Π
## T
H(t)Π◦Π
## T
Q(t)Π=Π
## T
(H(t)◦Q(t))Π.
## (45)
Based  on  our  previous  setting,H(t)◦Q(t) =
## ̃
H(t)can  be
seen as an equivalent channel matrix and the above derivation
process still holds. This therefore comes to the conclusion that
## Φ(
## ˆ
## H,A) =Π
## T
## Φ(H,A).
## APPENDIXB
## PROOF OFPROPOSITION2
Proof.To  prove(26)holds,  we  need  to  first  prove  that
## ˆ
r=Π
## T
r. To begin with, we have:
## ˆ
r=
## ∫
f
## (
## ˆ
## P(
## ˆ
## H),
## ˆ
## H,
## ˆ
x
## )
dˆm(
## ˆ
## H,
## ˆ
x).(46)
Combining with the assumption that
## ˆ
## P(
## ˆ
## H) =Π
## T
P(H), we
can get
## ˆ
r=
## ∫
f
## (
## Π
## T
## P(H),
## ˆ
## H,
## ˆ
x
## )
dˆm(
## ˆ
## H,
## ˆ
x).(47)

## 13
Implement the change of variables of
## ˆ
## Hand
## ˆ
xto get
## ˆ
r=
## ∫
f
## (
## Π
## T
## P(H),Π
## T
## HΠ,Π
## T
x
## )
dˆm(Π
## T
## HΠ,Π
## T
x).
## (48)
With the assumption that functionfis permutation equivariant,
there  isf
## (
## Π
## T
## P(H),Π
## T
## HΠ,Π
## T
x
## )
## =Π
## T
f(P(H),H,x).
Together with (24), this leads to:
## ˆ
r=
## ∫
## Π
## T
f(P(H),H,x)dm(H,x).(49)
Taking the permutation matrix out of the integration we can
get
## ˆ
r=Π
## T
r.(50)
With permutation invariance assumptions ofu
## 0
## (r)andu(r),
result(26)can be derived directly. Therefore, the permutations
of  the  network  and  its  correspondent  resource  allocation
functions result in rewards with the same utility, which indicates
(27) holds.
## APPENDIXC
## PROOF OFTHEOREM1
Proof.For problem(5), suppose that we have the optimal
solution  for  distributionm(H,x)asA
## ∗
with  the  optimal
strategy and reward denoted asΦ(H,A
## ∗
## )andr
## ∗
respectively.
Permute the network with matrixΠ∈ψ, based on Proposition
1, the parameterized allocation strategy satisfies:
## Φ(
## ˆ
## H,A
## ∗
## ) =Π
## T
## Φ(H,A
## ∗
## ).(51)
Following the derivation from (46) to (50),
## ˆ
r=
## ∫
f
## (
## Φ(
## ˆ
## H,A
## ∗
## ),
## ˆ
## H,
## ˆ
x
## )
dˆm(
## ˆ
## H,
## ˆ
x)(52)
## =Π
## T
r=
## ∫
f(Φ(H,A
## ∗
),H,x)dm(H,x).(53)
With the permutation invariance ofu
## 0
, we haveu(r) =u(
## ˆ
r).
Similarly, we suppose the optimal solution for distribution
## ˆm(
## ˆ
## H,
## ˆ
x)is
## ˆ
## A
## ∗
and we have that:
## Φ(
## ˆ
## H,
## ˆ
## A
## ∗
## ) =Π
## T
## Φ(H,
## ˆ
## A
## ∗
## ).(54)
## ˆ
r
## ∗
## =
## ∫
f
## (
## Φ(
## ˆ
## H,
## ˆ
## A
## ∗
## ),
## ˆ
## H,
## ˆ
x
## )
dˆm(
## ˆ
## H,
## ˆ
x)(55)
## =Π
## T
r=
## ∫
f
## (
## Φ(H,
## ˆ
## A
## ∗
),H,x
## )
dm(H,x).(56)
The utility function here satisfiesu(r) =u(
## ˆ
r
## ∗
## ).
## ˆ
r
## ∗
is optimal
forˆm(
## ˆ
## H,
## ˆ
x)andris feasible, whiler
## ∗
is optimal form(H,x)
andris feasible, we have
u
## 0
## (
## ˆ
r
## ∗
## )≥u
## 0
## (
## ˆ
r) =u
## 0
## (r
## ∗
## ),u
## 0
## (r
## ∗
## )≥u
## 0
## (r) =u(r
## ∗
## ).(57)
Therefore,  the  inequalities  must  be  equalities,  which  means
## A
## ∗
is  optimal  forˆm(
## ˆ
## H,
## ˆ
x)and
## ˆ
## A
## ∗
is  optimal  form(H,x).
This concludes the proof.
## REFERENCES
## [1]
Z. Wang, M. Eisen, and A. Ribeiro, “Decentralized wireless resource
allocation with graph neural networks,” in2020 54th Asilomar Conference
on Signals, Systems, and Computers.    IEEE, 2020, pp. 299–303.
## [2]
——, “Unsupervised learning for asynchronous resource allocation in
ad-hoc wireless networks,” inICASSP 2021-2021 IEEE International
Conference on Acoustics, Speech and Signal Processing (ICASSP).   IEEE,
2021, pp. 8143–8147.
## [3]
A. Ribeiro, “Optimal resource allocation in wireless communication and
networking,”J Wireless Com Network, no. 272, 2012.
[4]J. Zhang and D. Zheng, “A stochastic primal-dual algorithm for joint flow
control and mac design in multi-hop wireless networks,” inInformation
Sciences and Systems, 2006 40th Annual Conference on.    IEEE, 2006,
pp. 339–344.
[5]X. Wang, T. Chen, X. Chen, X. Zhou, and G. B. Giannakis, “Dynamic
resource allocation for smart-grid powered mimo downlink transmissions,”
IEEE Journal on Selected Areas in Communications, vol. 34, no. 12, pp.
## 3354–3365, 2016.
## [6]
A.  Khalili,  S.  Akhlaghi,  H.  Tabassum,  and  D.  W.  K.  Ng,  “Joint  user
association  and  resource  allocation  in  the  uplink  of  heterogeneous
networks,”IEEE  Wireless  Communications  Letters,  vol.  9,  no.  6,  pp.
## 804–808, 2020.
[7]C. S. Chen, K. W. Shum, and C. W. Sung, “Round-robin power control for
the weighted sum rate maximisation of wireless networks over multiple
interfering links,”European Transactions on Telecommunications, vol. 22,
no. 8, pp. 458–470, 2011.
## [8]
## A. K. Sangaiah, A. A. R. Hosseinabadi, M. B. Shareh, S. Y. Bozorgi Rad,
A.  Zolfagharian,  and  N.  Chilamkurti,  “Iot  resource  allocation  and
optimization  based  on  heuristic  algorithm,”Sensors,  vol.  20,  no.  2,
p. 539, 2020.
[9]A.  Liu,  V.  K.  Lau,  and  B.  Kananian,  “Stochastic  successive  convex
approximation for non-convex constrained stochastic optimization,”IEEE
Transactions on Signal Processing, vol. 67, no. 16, pp. 4189–4203, 2019.
[10]Y. K. Tun, A. Ndikumana, S. R. Pandey, Z. Han, and C. S. Hong, “Joint
radio resource allocation and content caching in heterogeneous virtualized
wireless networks,”IEEE Access, vol. 8, pp. 36 764–36 775, 2020.
[11]D. Xu, X. Che, C. Wu, S. Zhang, S. Xu, and S. Cao, “Energy-efficient
subchannel  and  power  allocation  for  hetnets  based  on  convolutional
neural network,”arXiv preprint arXiv:1903.00165, 2019.
## [12]
H.  Sun,  X.  Chen,  Q.  Shi,  M.  Hong,  X.  Fu,  and  N.  D.  Sidiropoulos,
“Learning to optimize: Training deep neural networks for wireless resource
management,”IEEE Transactions on Signal Processing, vol. 66, no. 20,
pp. 5438–5453, 2018.
[13]——, “Learning to optimize: Training deep neural networks for interfer-
ence management,”IEEE Transactions on Signal Processing, vol. 66,
no. 20, pp. 5438–5453, 2018.
[14]Z.  Xu,  Y.  Wang,  J.  Tang,  J.  Wang,  and  M.  C.  Gursoy,  “A  deep
reinforcement  learning  based  framework  for  power-efficient  resource
allocation  in  cloud  rans,”  in2017  IEEE  International  Conference  on
Communications (ICC).    IEEE, 2017, pp. 1–6.
[15]W.  Lee,  M.  Kim,  and  D.-H.  Cho,  “Deep  power  control:  Transmit
power  control  scheme  based  on  convolutional  neural  network,”IEEE
Communications Letters, vol. 22, no. 6, pp. 1276–1279, 2018.
## [16]
M. Eisen, C. Zhang, L. F. Chamon, D. D. Lee, and A. Ribeiro, “Learning
optimal resource allocations in wireless systems,”IEEE Transactions on
Signal Processing, vol. 67, no. 10, pp. 2775–2790, 2019.
[17]W.  Cui,  K.  Shen,  and  W.  Yu,  “Spatial  deep  learning  for  wireless
scheduling,”IEEE Journal on Selected Areas in Communications, vol. 37,
no. 6, pp. 1248–1261, 2019.
[18]M.  Lee,  G.  Yu,  and  G.  Y.  Li,  “Graph  embedding  based  wireless  link
scheduling with few training samples,”arXiv preprint arXiv:1906.02871,
## 2019.
[19]M. Eisen and A. R. Ribeiro, “Optimal wireless resource allocation with
random  edge  graph  neural  networks,”IEEE  Transactions  on  Signal
## Processing, 2020.
[20]N. Naderializadeh, M. Eisen, and A. Ribeiro, “Wireless power control
via counterfactual optimization of graph neural networks,”arXiv preprint
arXiv:2002.07631, 2020.
## [21]
J. Guo and C. Yang, “Structure of deep neural networks with a priori
information  in  wireless  tasks,”  inICC  2020-2020  IEEE  International
Conference on Communications (ICC).    IEEE, 2020, pp. 1–6.
## [22]
Y. Shen, Y. Shi, J. Zhang, and K. B. Letaief, “Graph neural networks for
scalable radio resource management: Architecture design and theoretical
analysis,”arXiv preprint arXiv:2007.07632, 2020.
[23]A. Chowdhury, G. Verma, C. Rao, A. Swami, and S. Segarra, “Unfolding
wmmse using graph neural networks for efficient power allocation,”IEEE
Transactions on Wireless Communications, 2021.
[24]——,  “Efficient  power  allocation  using  graph  neural  networks  and
deep algorithm unfolding,” inICASSP 2021-2021 IEEE International
Conference on Acoustics, Speech and Signal Processing (ICASSP).   IEEE,
2021, pp. 4725–4729.

## 14
## [25]
T. Jiang, H. V. Cheng, and W. Yu, “Learning to reflect and to beamform
for intelligent reflecting surface with implicit channel estimation,”IEEE
Journal on Selected Areas in Communications, 2021.
## [26]
Q. Hu, Y. Cai, Q. Shi, K. Xu, G. Yu, and Z. Ding, “Iterative algorithm
induced deep-unfolding neural networks: Precoding design for multiuser
mimo systems,”IEEE Transactions on Wireless Communications, vol. 20,
no. 2, pp. 1394–1410, 2020.
[27]Q. Hu, Y. Liu, Y. Cai, G. Yu, and Z. Ding, “Joint deep reinforcement
learning  and  unfolding:  Beam  selection  and  precoding  for  mmwave
multiuser mimo with lens arrays,”IEEE Journal on Selected Areas in
## Communications, 2021.
[28]A.  Viterbi,CDMA:  Principles  of  Spread  Spectrum  Communication.
## Pearson, 1995.
[29]A.  Chavez,  A.  Moukas,  and  P.  Maes,  “Challenger:  A  multi-agent
system for distributed resource allocation,” inProceedings of the first
international conference on Autonomous agents, 1997, pp. 323–331.
[30]M.  Belleschi,  G.  Fodor,  and  A.  Abrardo,  “Performance  analysis  of  a
distributed resource allocation scheme for d2d communications,” in2011
ieee globecom workshops (gc wkshps).    IEEE, 2011, pp. 358–362.
[31]Q. Shi, M. Razaviyayn, Z.-Q. Luo, and C. He, “An iteratively weighted
mmse  approach  to  distributed  sum-utility  maximization  for  a  mimo
interfering broadcast channel,”IEEE Transactions on Signal Processing,
vol. 59, no. 9, pp. 4331–4340, 2011.
[32]U. Challita, L. Dong, and W. Saad, “Proactive resource management in lte-
u systems: A deep learning perspective,”arXiv preprint arXiv:1702.07031,
## 2017.
## [33]
X. Li, J. Fang, W. Cheng, H. Duan, Z. Chen, and H. Li, “Intelligent power
control for spectrum sharing in cognitive radios: A deep reinforcement
learning approach,”IEEE access, vol. 6, pp. 25 463–25 473, 2018.
## [34]
O. Naparstek and K. Cohen, “Deep multi-user reinforcement learning for
distributed dynamic spectrum access,”IEEE Transactions on Wireless
Communications, vol. 18, no. 1, pp. 310–323, 2018.
## [35]
J.  Kim,  J.  Park,  J.  Noh,  and  S.  Cho,  “Completely  distributed  power
allocation using deep neural network for device to device communication
underlaying lte,”arXiv preprint arXiv:1802.02736, 2018.
[36]P. de Kerret, D. Gesbert, and M. Filippone, “Team deep neural networks
for interference channels,” in2018 IEEE International Conference on
Communications Workshops (ICC Workshops).    IEEE, 2018, pp. 1–6.
[37]H. Ye, G. Y. Li, and B.-H. F. Juang, “Deep reinforcement learning based
resource  allocation  for  v2v  communications,”IEEE  Transactions  on
Vehicular Technology, vol. 68, no. 4, pp. 3163–3173, 2019.
[38]N. Zhao, Y.-C. Liang, D. Niyato, Y. Pei, M. Wu, and Y. Jiang, “Deep
reinforcement  learning  for  user  association  and  resource  allocation
in  heterogeneous  cellular  networks,”IEEE  Transactions  on  Wireless
Communications, vol. 18, no. 11, pp. 5141–5152, 2019.
[39]Y.  S.  Nasir  and  D.  Guo,  “Multi-agent  deep  reinforcement  learning
for dynamic power allocation in wireless networks,”IEEE Journal on
Selected Areas in Communications, vol. 37, no. 10, pp. 2239–2250, 2019.
[40]N.  Naderializadeh,  J.  Sydir,  M.  Simsek,  and  H.  Nikopour,  “Resource
management in wireless networks via multi-agent deep reinforcement
learning,”arXiv preprint arXiv:2002.06215, 2020.
[41]F.  Gama,  A.  G.  Marques,  G.  Leus,  and  A.  Ribeiro,  “Convolutional
neural  network  architectures  for  signals  supported  on  graphs,”IEEE
Transactions on Signal Processing, vol. 67, no. 4, pp. 1034–1049, 2019.
[42]E. Tolstaya, F. Gama, J. Paulos, G. Pappas, V. Kumar, and A. Ribeiro,
“Learning decentralized controllers for robot swarms with graph neural
networks,” inConference on robot learning.   PMLR, 2020, pp. 671–682.
[43]A. Sandryhaila and J. M. Moura, “Big data analysis with signal processing
on graphs,”IEEE Signal Processing Magazine, vol. 31, no. 5, pp. 80–90,
## 2014.
[44]R. S. Sutton, D. A. McAllester, S. P. Singh, and Y. Mansour, “Policy
gradient methods for reinforcement learning with function approximation,”
inAdvances in neural information processing systems, 2000, pp. 1057–
## 1063.

## 1
## Learning Resilient Radio Resource Management
Policies with Graph Neural Networks
Navid NaderiAlizadeh, Mark Eisen, and Alejandro Ribeiro
Abstract—We  consider  the  problems  of  user  selection  and
power   control   in   wireless   interference   networks,   comprising
multiple  access  points  (APs)  communicating  with  a  group  of
user equipment devices (UEs) over a shared wireless medium. To
achieve a high aggregate rate, while ensuring fairness across all
users, we formulate aresilientradio resource management (RRM)
policy  optimization  problem  with  per-user  minimum-capacity
constraints  thatadaptto  the  underlying  network  conditions  via
learnable  slack  variables.  We  reformulate  the  problem  in  the
Lagrangian  dual  domain,  and  show  that  we  can  parameterize
the RRM policies using a finite set of parameters, which can be
trained  alongside  the  slack  and  dual  variables  via  an  unsuper-
vised  primal-dual  approach  thanks  to  a  provably  small  duality
gap. We use a scalable and permutation-equivariant graph neural
network  (GNN)  architecture  to  parameterize  the  RRM  policies
based on a graph topology derived from the instantaneous chan-
nel conditions. Through experimental results, we verify that the
minimum-capacity  constraints  adapt  to  the  underlying  network
configurations  and  channel  conditions.  We  further  demonstrate
that, thanks to such adaptation, our proposed method achieves a
superior tradeoff between the average rate and the 5
th
percentile
rate—a metric that quantifies the level of fairness in the resource
allocation  decisions—as  compared  to  baseline  algorithms.
Index  Terms—Wireless  power  control,  interference  channels,
resilient radio resource management, Lagrangian duality, primal-
dual  learning,  unsupervised  learning,  graph  neural  networks.
## I.  INTRODUCTION
As   5G   network   deployments   are   underway   across   the
world  and  research  studies  have  already  begun  on  future
6G technologies, wireless devices and services are becoming
more ubiquitous, leading to wireless communication networks
that are becoming increasingly complex. These networks will
provide connectivity to devices ranging from sensors and cell
phones to vehicles, drones, and mixed-reality headsets, shifting
the  paradigm  of  howthingsconnect  together.  This  will  give
rise  to  ultra-dense  deployment  scenarios,  where  a  massive
number of transmissions compete to obtain access to a limited
amount of wireless resources.
This  work  was  supported  in  part  by  ARL  DCIST  CRA  under  Grant
W911NF-17-2-0181,  in  part  by  NSF  under  Grant  CCF-2112665  (the  AI
Institute for Learning-Enabled Optimization at Scale, or TILOS), and in part
by NSF under Grant DMS-2031985 (the NSF-Simons Research Collaboration
on the Mathematical and Scientific Foundations of Deep Learning, or MoDL).
N.  NaderiAlizadeh  and  A.  Ribeiro  are  with  the  Department  of  Elec-
trical  and  Systems  Engineering,  University  of  Pennsylvania,  Philadelphia,
PA  19104,  USA  (e-mails:{nnaderi,  aribeiro}@seas.upenn.edu).  M.  Eisen
is  with  Intel  Labs,  Intel  Corporation,  Hillsboro,  OR  97124,  USA  (e-mail:
mark.eisen@intel.com).
This work was presented in part at the 2020 IEEE International Workshop
on  Signal  Processing  Advances  in  Wireless  Communications  (SPAWC)  [1]
and the 2022 IEEE International Conference on Acoustics, Speech and Signal
Processing (ICASSP) [2].
To deal with these challenges, there has been a plethora of
work on the problem ofradio resource management(RRM),
where  the  goal  is  to  efficiently  and  optimally  allocate  the
limited  time/frequency/spatial  resources  across  the  wireless
network.  The  approaches  proposed  in  the  literature  use  a
wide  variety  of  techniques  in  optimization,  information,  and
game theories in order to attack various RRM sub-problems,
including power control, link scheduling, cell association, sub-
carrier assignment, and beamforming [3]–[10].
Nevertheless,  the  aforementioned  RRM  problems  in  their
most  general  forms  are  typically  NP-hard,  implying  that  as
the  network  size  increases,  it  becomes  more  challenging  to
derive exact optimal solutions to them [11], [12]. That is why
most prior work in the literature devises approximate solutions
in various regimes of system parameters. With the success of
machine learning, and particularly deep learning, over the past
few  years,  learning-based  algorithms  have  emerged  to  solve
challenging  problems  in  wireless  communications,  including
for  resource  management  [13].  As  a  prominent  example,  for
the  class  of  power  allocation  problems,  several  approaches
have been proposed using tools from supervised, unsupervised,
self-supervised,  and  reinforcement  learning,  as  well  as  meta-
learning and graph representation learning [14]–[29].
A  large  portion  of  the  prior  work  on  learning-based  RRM
have consideredunconstrainedoptimization of network-wide
objective  functions,  e.g.,  sum-rate,  without  any  requirements
for  fair  allocation  of  resources  across  the  network.  More
recently,  the  authors  in  [15],  [25]  consideredrobustfor-
mulations  of  the  RRM  problem,  where  arbitrary  constraints
can  be  included  in  the  optimization  problem,  such  as  per-
user  minimum-capacity  requirements.  However,  in  wireless
networks, channel conditions fluctuate from time to time and
from  topology  to  topology.  Therefore,  even  for  a  constant
number  of  transmitters  and  receivers  within  a  given  network
area, a fixed and strict minimum-capacity constraint may not
be  satisfiable  for  some  of  the  receivers  with  poor  channel
conditions and is hard to define a priori.
In this paper, we intend to take one step further, and learn
resilientRRM policies that can adapt the system requirements
in a controlled way if the network conditions are so extreme
that  the  original  constraints  render  the  RRM  problem  infea-
sible.  In  particular,  we  consider  the  joint  RRM  problems  of
power  control  and  user  selection  in  a  wireless  interference
network, where the goal is to maximize a network-wide utility
function,  while  ensuring  all  users  in  the  network  are  treated
fairly.  We  introduce  a  resilient  RRM  formulation,  where  the
ergodic  long-term  average  rate  of  each  user  is  forced  to  be
lower-bounded  by  anadaptiveminimum-capacity  constraint,
arXiv:2203.11012v2  [eess.SP]  15 Mar 2023

## 2
which is learned via an optimizedslackvariable [30], [31].
We  reformulate  the  aforementioned  constrained  optimiza-
tion  problem  in  the  Lagrangian  dual  domain,  and  propose  a
gradient-based  primal-dual  algorithm  to  learn  optimal  RRM
policies and their associated optimal constraint slacks, as well
as  the  dual  variables  corresponding  to  each  constraint  in  the
original optimization problem. We demonstrate how the search
over  infinite-dimensional  RRM  policies  can  be  replaced  by
optimization  over  a  finite  set  of  parameters  that  can  be  used
toparameterizethe RRM polices. Under mild assumptions, we
prove  that  such  a  parameterization  only  leads  to  a  negligible
duality  gap,  hence  enabling  us  to  use  the  aforementioned
primal-dual  approach  to  iteratively  update  the  RRM  policy
parameters  over  the  course  of  training.  We  use  a  scalable
graph neural network (GNN) architecture to parameterize the
primal RRM policies, based on a graph topology induced by
the underlying instantaneous channel conditions.
We  numerically  evaluate  the  performance  of  our  proposed
method  on  a  range  of  system  configurations,  and  show  the
superior  scalability  and  transferability  of  the  proposed  GNN
parameterization  as  compared  to  baseline  methods.  We  also
show how the resilient formulation of the RRM problem trains
the per-user slack variables to adapt to the underlying network
topology,  increasing  in  value  for  users  in  poor  network  con-
ditions, hence relaxing their minimum-capacity constraints.
The rest of this paper is organized as follows. In Section II,
we  present  the  system  model  and  formulate  the  problem.  In
Section III, we describe the Lagrangian dual formulation and
the proposed primal-dual framework. In Section IV, we show
how  the  RRM  policies  can  be  parameterized  using  a  shared
GNN architecture. In Section V, we present our experimental
results. Finally, we conclude the paper in Section VI.
## II.  SYSTEMMODEL ANDPROBLEMFORMULATION
We  consider  a  wireless  interference  network  with  a  set
ofmaccess  points,  or  APs,{AP
i
## }
m
i=1
and  a  set  ofnuser
equipment devices, or UEs,{UE
j
## }
n
j=1
, where the APs intend
to communicate with the set of UEs across the network. Before
communication begins, an AP-UE association procedure takes
place,  where  each  UE  gets  associated  with  a  unique  AP
to  be  served  by.  We  assume  that  this  association  procedure
effectively partitions the network into a set ofmdisjointcells.
In particular, denoting the set of UEs associated withAP
i
by
## R
i
⊆{1,...,n}, we have
## R
i
## 6=∅,∀i∈{1,...,m},(1a)
## R
i
## ∩R
j
## =∅,∀(i,j)∈{1,...,m}
## 2
s.t.i6=j,(1b)
m
## ⋃
i=1
## R
i
## ={1,...,n},(1c)
where  (1a)  implies  that  each  AP  has  at  least  one  associated
user,  (1b)  implies  that  no  user  is  associated  with  more  than
one  AP,  and  (1c)  suggests  that  the  sets  of  associated  users
to  different  APs  cover  all  the  users  across  the  network.  For
a  given  userUE
j
,  we  let[j]denote  the  index  of  its  unique
associated AP.
The channel gain between each access pointAP
i
and each
userUE
j
in the network is a random variable denoted byh
ij
## .
We collect all the channel gains across the network in a matrix,
denoted  byH∈ H ⊆C
m×n
,  drawn  from  an  underlying
distributionD
## H
. Assuming that all transmissions occur at the
same  time  and  on  the  same  frequency  band,  they  will  cause
interference  on  each  other.  Therefore,  each  AP  needs  to  set
its  transmit  power  so  as  to  optimize  a  global,  network-wide
objective,  such  as  sum-throughput.  Moreover,  assuming  that
each AP can serve a single user at each time step, it also needs
to  decide  on  which  user  to  serve  from  its  set  of  associated
users. Given a maximum transmit power ofP
max
, we denote
the  vector  of  power  allocation  variables  byp∈[0,P
max
## ]
m
## ,
whosei
th
component,p
i
,  represents  the  transmit  power  allo-
cated  toAP
i
.  We  also  letγ∈ {0,1}
n
denote  the  vector  of
user  selection  decisions,  whosej
th
component,γ
j
,  indicates
whetherUE
j
has been selected to be served by its associated
## AP
## [j]
. Then, the signal-to-interference-plus-noise ratio (SINR)
at each userUE
j
can be written as
## SINR
j
(H,p,γ) =
γ
j
## ∣
## ∣
h
## [j]j
## ∣
## ∣
## 2
p
## [j]
## N+
## ∑
m
i=1, i6=[j]
## |h
ij
## |
## 2
p
i
## ,(2)
whereNdenotes the noise variance. The Shannon capacity of
the link betweenAP
## [j]
andUE
j
is then given by
f
j
(H,p,γ) = log
## 2
## (1 +SINR
j
(H,p,γ)).(3)
Due to the aforementioned short-term fading phenomenon,
channel  realizations  vary  over  time,  implying  that  the  power
allocation variables also need to be modified temporally. This
motivates  considering  anergodic  averageratex
j
,  which  is
limited  by  the  ergodic  Shannon  limitE
## H
## [f
j
(H,p,γ)],  to
capture  the  throughput  experienced  by  each  userUE
j
over
a  long  period  of  time  assuming  that  the  underlying  fading
random  process  is  stationary  [32]–[35].  This  is  motivated
by  prior  studies  on  optimizing  the  ergodic  performance  and
characterizing  the  ergodic  capacity  regions  of  time-varying
wireless  networks,  which  are  well-established  problems  in
the  queuing  and  information  theory  literature  [36]–[38].  The
goal  is  to  determine  power  allocation  and  user  selection
policies,p(H)andγ(H),  that  take  as  input  an  instanta-
neous  channel  realizationHand  determine  the  power  levels
p(H)  =  [p
## 1
(H)... p
m
## (H)]
## T
and  user  selection  decisions
γ(H) = [γ
## 1
(H)... γ
n
## (H)]
## T
, respectively.
## 1
We formulate the joint power allocation and user selection
problem, which we refer to as theradio resource management
(RRM)  problem,  as  follows,  where  we  seek  to  maximize  a
concave utilityU(x), i.e.,
max
p,γ,x
## U(x),(4a)
s.t.x≤E
## H
[f(H,p(H),γ(H))],(4b)
x≥f
min
## ,(4c)
p(H)∈[0,P
max
## ]
m
,γ(H)∈Γ
## R
n,m
## .(4d)
## 1
The  implementation  of  the  power  allocation  and  user  selection  policies,
p(H)andγ(H), requires the knowledge of channel state information (CSI)
at the transmitter side (i.e., CSIT), where the APs have knowledge of the CSI
of i) their signal links to their associated users, ii) their outgoing interference
links  to  other  users,  and  iii)  the  incoming  interference  caused  by  other  APs
to  their  associated  users.  Such  a  CSIT  assumption  can  be  realized  using
feedback  links,  where  the  users  periodically  measure  and  feedback  their
received signal/interference powers to the corresponding APs.

## 3
In (4d), the user selection constraint set,Γ
## R
n,m
, is defined as
## Γ
## R
n,m
## :
## =
## 
## 
## 
γ(H)∈{0,1}
n
## ∣
## ∣
## ∣
## ∣
## ∣
## ∣
## ∑
j∈R
i
γ
j
(H) = 1,∀i∈{1,...,m}
## 
## 
## 
## .
Observe  that  in  (4c),  we  specify  a  constraint  on  the  long-
term  capacity  for  thei
th
user  to  be  at  leastf
i,min
## .  These
minimum capacity constraints are included so as to avoid al-
locating all resources to “cell-center” users, which experience
higher average signal-to-interference ratio (SIR) levels, hence
balancing  the  RRM  policies  to  treat  “cell-center”  and  “cell-
edge”  users  (i.e.,  those  with  low  average  SIR  values)fairly.
We further constrain the user selection policy in (4d) toΓ
## R
n,m
## ,
where each AP is only allowed to serve one of its associated
users at each time step. Note that the formulation in (4) allows
for an access pointAP
i
to not serve any of its associated users
at  a  given  time  step  by  setting  its  transmit  power  to  zero,
regardless of the user selection decisions{γ
j
## (H)}
j∈R
i
## .
## A.  Resilient Radio Resource Management
A fundamental challenge exists in tackling the RRM prob-
lem  in  (4)  due  to  the  potentially  unknown  or  ill-defined
minimum-capacity  constraints  in  (4c).  Indeed,  solving  (4)
directly requires explicit a priori knowledge of the minimum-
rate requirements,f
min
. However, such requirements may not
be known in practice. Even if these requirements are specified,
e.g., by a certain application, they may be infeasible in certain
network configurations, i.e., outside the network’s information-
theoretic ergodic capacity region, due to the complex interfer-
ence patterns between concurrent transmissions.
We address this problem by introducing aslacktermzfor
the  constraints,  and  instead  find  the  optimal  RRM  policies
under the loosened constraints [30], [31]. If for a given user,
the  original  minimum  capacity  off
i,min
is  too  strict  and
not  achievable  due  to  poor  signal  and/or  strong  interference
levels, the additional slackz
i
will address such infeasibility by
making the constraint adapt to network conditions. However,
any increase in slackz
i
will render a solution further from the
intended  solution  of  (4),  since  an  arbitrarily  large  slack  will
render  the  corresponding  constraint  irrelevant.  We,  therefore,
impose  an  additional  cost  on  the  slack  vectorz,  resulting  in
theresilientformulation of (4), defined as
max
p,γ,x,z
## U(x)−
α
## 2
## ‖z‖
## 2
## 2
## ,(5a)
s.t.x≤E
## H
[f(H,p(H),γ(H))],(5b)
x≥f
min
## −z,(5c)
p(H)∈[0,P
max
## ]
m
,γ(H)∈Γ
## R
n,m
## ,z≥0.(5d)
We  denote  the  optimal  value  of  (5)  byP
## ∗
.  In  (5),  along
with  optimizing  the  RRM  policiespandγand  ergodic
average  ratesx,  we  also  optimize  the  value  of  the  slack
zthat  optimally  trades  off  the  additional  utility  obtained
from relaxing  the constraint  and the  additional cost  from the
slack  itself  weighted  byα≥0.  The  resilient  problem  is
necessarily feasible aszcan always be made large to render
(5c)  satisfied.  Indeed,  the  optimal  slackzmustbe  at  least
as  large  as  the  difference  between  the  user-selected  goals
f
min
and the fundamental minimum rates achievable under the
given  network  configuration.  By  imposing  a  negative  utility
on  large  values  ofz,  the  optimization  of  slack  variables  will
implicitly  loosen  (5c)  only  enough  to  maximize  a  tradeoff
between  the  resulting  utilityUand  the  fairness  achieved  via
stricter minimum-capacity constraints.
Remark  1  (Fairness  Measures)Note  that  using  minimum-
capacity  constraints  is  only  one  way  of  enforcing  and  quan-
tifying  fairness,  and  in  general,  one  can  consider  a  broader
family  of  fairness  measures  respecting  the  fundamental  fair-
ness  axioms  [39].  Moreover,  in  many  practical  wireless  sys-
tem  settings,  users  have  to  satisfy  certain  minimum-capacity
requirements  to  be  admitted  into  the  network.  Our  proposed
resilient  formulation  can  effectively  prevent  this  from  hap-
pening  by  sacrificing  other  users’  rates  by  a  small  amount,
hence  contributing  to  the  fairness  of  the  resulting  allocation
of resources across the network.
Remark  2  (Negative  Slack  Values)Note  that  in  (5d),  we
have constrained the slack values to be non-negative, i.e.,z≥
-  However,  certain  network  configurations  might  exist  with
favorable channel conditions, in which the original minimum-
capacity  constraints  can  be  readily  satisfied.  In  such  cases,
the restriction on non-negative slack values can be relaxed to
enable negative slacks that can further tighten the constraints
and  enhance  the  per-user  rates.  Note  that  such  higher  rates
can also be encouraged via a monotonically-increasing utility
Uin (5a), such as sum-rate, as we will use later in this paper.
## III.  PROPOSEDPRIMAL-DUALLEARNINGFRAMEWORK
## A.  Lagrangian Dual Formulation
To  address  the  existence  of  constraints  in  (5),  we  refor-
mulate  the  resilient  problem  in  the  Lagrangian  dual  domain.
Despite the non-convexity of the capacity function in (3) ren-
dering the resilient program non-convex, it is known that under
mild conditions on the channel distributions (in particular, the
distributions having no point of positive probability, i.e., being
non-atomic), the RRM problem exhibits zero duality gap [40].
We can then proceed with the following reformulation without
any loss in optimality.
To  derive  the  Lagrangian  dual  problem,  we  first  introduce
the  Lagrangian  function,  with  non-negative  dual  multiplier
functionsλ∈R
n
## +
andμ∈R
n
## +
associated with each constraint
in (5), as
## L(p,γ,x,z,λ,μ)
=U(x)−
α
## 2
## ‖z‖
## 2
## 2
## −λ
## T
[x−E
## H
[f(H,p(H),γ(H))]]
## −μ
## T
## [f
min
## −z−x].(6)
The  Lagrangian  in  (6)  provides  a  single,  unconstrained  ob-
jective function, which we can optimize using gradient-based
methods. In particular, we seek to maximize over the so-called
primal  functionsp,γ,x,z,  while  subsequently  minimizing
over the dual functionsλ,μ, i.e.,
## D
## ∗
## :
= min
λ,μ
max
p,γ,x,z
## L(p,γ,x,z,λ,μ).(7)

## 4
The  dual  minimization  in  (7)  is  considered  over  all  non-
negative  valued  functions  while  the  primal  maximization  is
considered  over  functions  of  forms  given  in  (5d).  Note  that
the  Lagrangian  needs  to  include  terms  corresponding  to  the
constraints  in  (5d).  However,  alternatively,  we  can  enforce
these  constraints  by  choosing  proper  model  output  functions
(e.g.,  via  sigmoid,  softmax,  and  ReLU  functions  as  we  will
demonstrate  later  in  the  paper),  which  effectively  removes
the  need  for  including  them  explicitly  in  the  Lagrangian
and  reduces  the  number  of  required  dual  parameters.  Due
to the aforementioned zero duality gap property of the RRM
problem, the solution to (7) incurs no loss in optimality relative
to the original resilient problem in (5), i.e.,D
## ∗
## =P
## ∗
## .
While  the  dual  formulation  in  (7)  removes  the  complexity
of  constraints  present  in  (5),  it  remains  a  challenging  and
often  intractable  problem  to  solve  in  practice.  Solving  (7)
requires   a   saddle-point   functional   optimization—i.e.,   such
optimal policies need to be defined for each possible stateH
and, therefore, (7) can be considered as an infinite-dimensional
optimization  problem.  We  address  this  issue  via  aparame-
terizeddual-based  framework  for  solving  the  resilient  RRM
problem in (5), or more specifically, its dual version in (7).
B.  Parameterization of the Primal RRM Policies
We  propose  to  tackle  the  statistical  regression  problem
in  (7)  viaparameterization,  where  we  replace  the  infinite-
dimensional  functional  optimization  with  optimization  over
a  set  of  parameters  of  predetermined  form.  Recall  that,  in
the  given  problem,  we  seek  to  find  optimal  RRM  policies
that, once trained, can be generalized to unseen configurations
during  system  operation.  We  thus  replace  each  of  the  primal
RRM policiesg(·)with a respective parameterizationg(·;θ
g
## )
that is fully specified by a finite-dimensional parameter vector
θ
g
## ∈R
q
g
.  With  this  substitution,  we  obtain  the  following
parameterized Lagrangian function,
## L
θ
## (θ
p
## ,θ
γ
## ,x,z,λ,μ)
## :
=L(p(·;θ
p
## ),γ(·;θ
γ
## ),x,z,λ,μ),(8)
where we have used as inputs to the standard Lagrangian in (6)
the parameterized RRM policy definitions. The parameterized
dual resilient problem is subsequently defined as
## D
## ∗
θ
## :
= min
λ,μ
max
θ
p
## ,θ
γ
## ,x,z
## L
θ
## (θ
p
## ,θ
γ
## ,x,z,λ,μ).(9)
Unlike  the  unparameterized  dual  problem  in  (7),  thepa-
rameterizeddual problem in (9) does not exhibit null duality
gap  due  to  the  non-convexity  of  the  constraint  (5b).  Thus,
its  relation  to  the  original  resilient  problem  in  (5)  is  not
immediately  evident.  However,  a  connection  can  be  made
between these two problems by considering a particular class
of  parameterizations  that  are  sufficiently  dense  in  their  rep-
resentational  abilities.  We  make  the  following  definition  of
so-callednear-universalparameterizations:
Definition  1A  parameterizationg(·;θ
g
## )withθ
g
∈Θis  a
near-universal parameterization of degree >0for functions
inFif, for anyf∈F,∃θ
g
∈Θsuch that
## E
## H
‖f(H)−g(H;θ
g
## )‖
## ∞
## ≤.(10)
Using  Definition  1,  we  may  in  fact  bound  the  difference
between  the  optimal  value  obtained  via  (9)  and  the  optimal
value  obtained  via  (5)  despite  the  non-convexities  present  in
the problem when we utilize near-universal parameterizations
to represent the primal RRM policies. In proving this result, we
need to introduce some restrictions to the problem formulation
that we state as assumptions next.
Assumption  1The probability distributionD
## H
is non-atomic
inH, i.e., for any setE ⊆Hof nonzero probability, there exists
a nonzero probability strict subsetE
## ′
⊂Eof lower probability,
## 0<E
## H
## (I(E
## ′
## ))<E
## H
## (I(E)).
Assumption  2Slater’s  condition  holds  for(5).  Especially,
there  exist  variablesx
## 0
## ,p
## 0
(H),  andγ
## 0
(H)and  a  strictly
positive scalar constantσ >0such that
## E
## H
[f(H,p
## 0
(H),γ
## 0
(H))]−x
## 0
## ≥σ1.(11)
Assumption  3Theexpectedperformancefunction
E[f(H,p(H),γ(H))]is expectation-wise Lipschitz onp(H)
andγ(H)for  all  fading  realizationsH.  Specifically,  for  any
pair of power allocation policiesp
## 1
(H),p
## 2
## (H)∈[0,P
max
## ]
m
and  user  selection  policiesγ
## 1
(H),γ
## 2
## (H)∈Γ
## R
n,m
,  there  are
constantsL
p
andL
γ
such that
E‖f(H,p
## 1
(H),γ(H))−f(H,p
## 2
(H),γ(H))‖
## ∞
## ≤L
p
## E‖p
## 1
(H)−p
## 2
## (H)‖
## ∞
## ,(12)
E‖f(H,p(H),γ
## 1
(H))−f(H,p(H),γ
## 2
## (H))‖
## ∞
## ≤L
γ
## E‖γ
## 1
(H)−γ
## 2
## (H)‖
## ∞
## .(13)
Assumptions  1–3  place  a  set  of  mild  assumptions  on  the
scope  of  (5)  and  necessary  for  the  subsequent  analysis.  As-
sumption  1  states  that  there  are  no  points  of  strictly  positive
probability  in  the  distributionD
## H
,  which  is  a  reasonable
assumption provided that the channel fading states observed in
practice take on a continuum of values. Assumption 2 simply
states  that  service  demands  can  be  provisioned  with  some
slack, which is generally realizable in (5) via sufficiently small
xand largez. Assumption 3 is a continuity statement on each
of  the  dimensions  of  the  expectation  of  the  utility  function
Uand  the  rate  functionf—we  point  out  this  is  weaker  than
general Lipschitz continuity.
As  previously  mentioned,  the  duality  gap  of  the  original
unparameterized problem in (5) is known to be null, implying
## D
## ∗
## =P
## ∗
[40].  This  result  does  not  directly  apply  to  the
parameterized  dual  problem  in  (9)  due  to  the  restriction  of
the  optimization  to  a  finite-dimensional  space  of  learning
parameters. However, given validity of Assumptions 1–3 and
using a parameterization that is near-universal in the sense of
Definition  1,  we  show  that  the  duality/parameterization  gap
## |D
## ∗
θ
## −P
## ∗
|between  problems  (5)  and  (9)  is  small,  as  we
formally state next.
Theorem  1Consider  the  resilient  RRM  problem  in(5)and
its  parameterized  Lagrangian  dual  in(9),  in  which  each  of
the  parameterizationsg(·;θ
g
)is  near-universal  with  degree
## 
g
in the sense of Definition 1 for both primal RRM policies

## 5
Algorithm  1Primal-Dual Learning of Resilient RRM Policies
1:Input:Primal and dual learning rates(η
p
## ,η
γ
## ,η
x
## ,η
z
## ,η
λ
## ,η
μ
), # time steps per configurationT.
2:Initialize RRM policy parameters(θ
p
## 0
## ,θ
γ
## 0
## ).
3:Initialize primal and dual variables(x
## 0
## ,z
## 0
## ,λ
## 0
## ,μ
## 0
## ) = (0,0,0,0).
4:Draw a sequence ofTfading states{H
t
## }
## T
t=1
according toD
## H
## .
## 5:k←0.
6:whilenot convergeddo
7:Update primal RRM policy parameters (see (17)-(18)).
8:Update ergodic long-term average rate and slack variables (see (19)-(20)).
9:Update dual policy parameters (see (21)-(22)).
## 10:k←k+ 1.
11:end while
## 12:
## (
θ
## ∗
p
## ,θ
## ∗
γ
## ,x
## ∗
## ,z
## ∗
## ,λ
## ∗
## ,μ
## ∗
## )
## ←(θ
p
k
## ,θ
γ
k
## ,x
k
## ,z
k
## ,λ
k
## ,μ
k
## ).
13:Return:Final primal and dual policy parameters and variables
## (
θ
## ∗
p
## ,θ
## ∗
γ
## ,x
## ∗
## ,z
## ∗
## ,λ
## ∗
## ,μ
## ∗
## )
## .
g∈{p,γ}. If Assumptions 1–3 hold, then the dual valueD
## ∗
θ
is bounded as
## P
## ∗
## −
p
## L
f
## ∥
## ∥
## ∥
## ̃
λ
## ∗
## ∥
## ∥
## ∥
## 1
## ≤D
## ∗
θ
## ≤P
## ∗
## ,(14)
where
## ̃
λ
## ∗
## =  [λ
## ∗
## ;μ
## ∗
]denotes  the  optimal  dual  variables  in
## (7),
p
= max{
p
## ,
γ
}, andL
f
= max{L
p
## ,L
γ
## }.
Proof:See Appendix A.
In  Theorem  1,  we  establish  that  the  solution  found  via
the  parameterized  dual  problem  in  (9)  is  close  to  that  of
the  original  unparameterized  resilient  RRM  problem  in  (5)
when  near-universal  parameterizations  are  used  to  represent
the primal RRM policies. The degree of this difference is pro-
portional to the degree of near-universality used in the learning
parameterization.  This  allows  us  to  use  stochastic  primal-
dual  methods  that  operate  directly  on  the  finite-dimensional,
unconstrained problem in (9), as we discuss next.
C.  Unsupervised Empirical Primal-Dual Learning
Since  we  do  not  have  access  to  the  underlying  fading
distributionD
## H
, we resort to anempiricalformulation of the
Lagrangian function (8), where the expectation is replaced by
an empirical sample mean. In particular, we draw a sequence
ofTfading  samples{H
t
## }
## T
t=1
according  to  the  distribution
## D
## H
. This leads to the empirical parameterized Lagrangian
## ˆ
## L
θ
## (θ
p
## ,θ
γ
## ,x,z,λ,μ)
=U(x)−
α
## 2
## ‖z‖
## 2
## 2
## −λ
## T
## [
x−
## ˆ
## E
## H
[f(H,p(H;θ
p
),γ(H;θ
γ
## ))]
## ]
## −μ
## T
## [f
min
## −z−x],(15)
where for any functionF:H→R, we define
## ˆ
## E
## H
## [F(H)]
## :
## =
## 1
## T
## T
## ∑
t=1
## F(H
t
## ).(16)
We   can   now   derive   the   updates   over   an   iteration   in-
dexkfor  each  of  the  primal  and  dual  parameters/variables
by   either   adding   or   subtracting   the   partial   gradient   of
## ˆ
## L
θ
## (θ
p
## ,θ
γ
,x,z,λ,μ)with respect to that variable. For power
allocation and user selection policies, this gives us the updates,
θ
p
k+1
## =θ
p
k
## +η
p
## ∇
θ
p
## {
λ
## T
## ˆ
## E
## H
[f(H,p(H),γ(H))]
## }
## ,(17)
θ
γ
k+1
## =θ
γ
k
## +η
γ
## ∇
θ
γ
## {
λ
## T
## ˆ
## E
## H
[f(H,p(H),γ(H))]
## }
## ,(18)
whereη
p
## ,η
γ
>0denote  learning  rates  corresponding  to
the  primal  RRM  policy  parameters  variablesθ
p
andθ
γ
## ,
respectively.  Moreover,  the  ergodic  average  rate  and  slack
variables are, respectively, updated as
x
k+1
## =x
k
## +η
x
## (∇
x
k
{U(x
k
## )}+μ
k
## −λ
k
## ),(19)
z
k+1
## = [z
k
## +η
z
## (μ
k
## −αz
k
## )]
## +
## ,(20)
whereη
x
## ,η
z
>0respectively  denote  the  learning  rates
corresponding to the ergodic average rate and slack variables
xandz,  and[·]
## +
## :
=  max(·,0).  Finally,  we  descend  on  the
dual  variables  using  the  associated  partial  gradients  of  the
Lagrangian, i.e.,
λ
k+1
## =
## [
λ
k
## −η
λ
## (
x
k
## −
## ˆ
## E
## H
[f(H,p(H),γ(H))]
## )]
## +
## ,(21)
μ
k+1
## = [μ
k
## −η
μ
## (f
min
## −z
k
## −x
k
## )]
## +
## ,(22)
whereη
λ
## ,η
μ
>0respectively represent learning rates corre-
sponding to the dual variablesλandμ.
The primal-dual gradient  updates in (17)-(22) successively
move the primal and dual variables towards the maximum and
minimum points of the Lagrangian dual function, respectively.
The complete resilient primal-dual learning algorithm is sum-
marized  in  Algorithm  1.  Observe  that  the  proposed  method
isunsupervisedin the sense that we update the primal, slack,
and dual variables so as to optimize the objective function and
constraints in (5) directly rather than with labeled solutions.
Remark  3  (Generalization  Across  Configurations)Itis
important  to  note  that  the  original  and  resilient  problem
formulations in Section II, alongside the primal-dual learning
method   in   Algorithm   1,   train   the   parameterized   RRM
policies  to  operate  only  on  asingle  network  configuration,
i.e.,   realization   of   the   placement   of   APs   and   UEs,   the
corresponding   long-term   fading   state,   and   the   user-AP
association   topology.   However,   in   practice,   we   need   the
learned RRM policy parameterizations togeneralizeto novel

## 6
scenarios,   unseen   during   the   training   process.   Therefore,
the  problem  we  are  actually  interested  in  is  that  of  finding
RRM  policies  that  optimize  the  performance  of  afamily  of
configurations,  so  that  the  trained  policies  can  generalize
across  configurations  once  training  is  complete.  We  defer
the  details  of  training  resilient  RRM  policies  over  a  family
of   configurations,   including   the   corresponding   problem
formulation and practical considerations, to Appendix B.
Remark  4  (Structured  Parameterizations)Observe that, in
the formulation of the parameterized dual problem in (9) and
the  subsequent  primal-dual  algorithm,  we  make  an  implicit
assumption that the chosen parameterizations properly adhere
to the same structure imposed on the unparameterized policies.
That is, the primal policy parameterizations take values of as-
sociated forms in (5d). Selecting appropriate parameterizations
thus requires consideration of these imposed structures, which
can  typically  be  enforced  by  standard  output  layer  functions
(e.g.,  sigmoid,  Softmax,  ReLU,  etc.)—see  Section  IV-B  for
details as applied to the RRM problem.
## IV.  PARAMETERIZINGRESILIENTRRM POLICES VIA
## GRAPHNEURALNETWORKS
The   choice   of   parameterization   functions   is   critical   in
achieving  optimal  RRM  policies  with  good  practical  perfor-
mance  when  solving  (5).  Fully-connected  deep  neural  net-
works  (DNNs)  are  a  proper  choice  here,  due  to  their  univer-
sality  property,  which  states  that  given  enough  depth  and/or
width,  they  have  sufficient  expressive  power  to  approximate
any  function  with  any  desired  accuracy  [15],  [41].  However,
despite  their  theoretical  properties,  such  a  parameterization
does not scale well—as the parameter dimension (particularly
in the input and output layers) grows with number of APs and
UEs in the network, i.e.,mandn—and more critically does
not generalize over varying network topologies.
In  this  section,  we  discuss  and  develop  a  graph  neural
network  (GNN)  architecture  suitable  for  solving  the  RRM
problem in networks of any size. In particular, we propose to
use  GNNs  as  parameterizations  for  the  primal  RRM  policies
outlined  in  Section  III.  Broadly  speaking,  GNNs  can  be
viewed  as  a  generalization  of  convolutional  neural  network
(CNN)  architectures,  whose  popularity  and  practical  bene-
fits  stem  largely  from  their  significantly  reduced  parameter
dimension  relative  to  traditional  DNNs,  their  invariance  to
input size, and their so-called permutation equivariance. GNNs
generalize  the  convolutional  operations  performed  in  CNNs
with  a  convolution  performed  on  arbitrarily  structured  data
[42]–[45].  Moreover,  certain  GNN  architectures  are  known
to  satisfy  the  near-universality  assumption  in  Definition  1
for  the  class  of  continuous,  equivariant  functions  [46],  thus
making them suitable for achieving small error in duality gap.
Note that GNN architectures have been previously used in the
literature  in  the  context  of  resource  management  in  wireless
network  (see,  e.g.,  [13],  [19],  [24],  [25]).  However,  in  this
work,  we  specifically  leverage  GNN-based  parameterizations
in  conjunction  with  an  unsupervised  resilient  formulation  of
the RRM problem as outlined in Sections II-III, which has not
been done in prior work.
## 1
## ℛ
## !
(Associated to AP
## 2
## )
## ℛ
## "
(Associated to AP
## 1
## )
## 2
## 3
## 4
## 5
Fig.  1:  The  weighted  directed  graphGin  a  network  withm= 2APs  and
n= 5UEs, where the sets of associated users for the two APs are given by
## R
## 1
={1,2}andR
## 2
={3,4,5}.  The  self-loops  (in  green)  represent  the
signal edges, while the edges between each two pairs of connected users (in
orange) represent theinterference edges.
## A.  Graph Construction
We  consider  the  data  structure  in  the  form  of  a  directed
graphG= (V,E,w), whereVdenotes the set of graph nodes,
connected by directed edges inE, andw:E →Ris a function
that determines the edge weights. More specifically, we define
V={1,...,n},  where  each  node  represents  a  user.  As  for
the edges, we defineEto include two edge types:
•Signal edges.These are self-loops from each node to itself
that  represent  the  direct  link  between  each  user  and  its
serving AP. In particular, for each userUE
j
## ,j∈{1,...,m},
with the  associatedAP
## [j]
, there  is an edge  from nodejto
itself,  i.e.,(j,j)∈ E,  with  its  weight  being  a  function  of
the  channel  gain  betweenAP
## [j]
andUE
j
,  i.e.,w(j,j)  =
e(h
## [j]j
), wheree:C→Ris an arbitrary function.
•Interference  edges.These  are  edges  representing  the  in-
terference  caused  by  each  AP  at  its  un-associated  users.
Specifically, for each two distinct usersUE
j
andUE
j
## ′
with
distinct serving APs (i.e.,[j]6= [j
## ′
]), there is an edge from
nodejto  nodej
## ′
,  i.e.,(j,j
## ′
)∈ E,  with  its  weight  being
w(j,j
## ′
## ) =e(h
## [j]j
## ′
## ).
Figure 1 illustrates an example of the graphGin a network
withm=  2APs  andn=  5UEs,  where  the  sets  of  users
served byAP
## 1
andAP
## 2
are given byR
## 1
={1,2}andR
## 2
## =
{3,4,5}, respectively. Based on the graphG, we use a GNN
architecture for implementing the primal RRM policies, which
we discuss next.
Remark  5  (Graph  Sparsification)While it is reasonable to
keep all the signal edges in the graph, whether strong or weak,
it  is  also  possible  to  make  the  graph  sparser  and  structurally
asymmetric by removing a subset of interference edges corre-
sponding to “weak” interference links in the original network,
as  for  example  done  in  [1].  Defining  and  identifying  such
“weak”  interference  links  is,  in  and  of  itself,  an  interesting
research  question,  and  sufficient  conditions  for  information-
theoretic  optimality  of  treating  interference  as  noise  (e.g.,  as
proposed in [8], [47]) can be leveraged to that end.
B.  GNN Architecture
For  each  nodev∈ V,  lety
## 0
v
## ∈R
## F
## 0
denote  the  initial
feature  vectorcorresponding  to  nodev,  whereF
## 0
represents
the number of initial features per node. These feature vectors

## 7
then  go  through  multiple  rounds,  i.e.,layers,  of  message
passing  and  aggregation  along  the  edges  of  the  graphG.
LettingLdenote  the  number  of  such  layers,  for  every  layer
l∈ {1,...,L}, we  represent the feature  vector of each  node
vbyy
l
v
## ∈R
## F
l
,  whereF
l
denotes  the  number  of  features
per  node  at  layerl.  Each  such  feature  vector  is  derived  as
an  aggregation  of  the  features  of  nodevand  its  neighbors
from the previous layer, as well as itsincomingedge weights
(including its self-loop), i.e.,
y
l
v
## = Ψ
l
## (
y
l−1
v
## ,w(v,v),
## {
y
l−1
u
## ,w(u,v)
## }
u∈N
v
## ;θ
l
## )
## ,(23)
whereΨ
l
## (·;θ
l
)denotes  a  potentially  non-linear  aggregation
function,  parameterized  through  a  set  of  parametersθ
l
,  and
## N
v
is defined as the set of neighbors of nodev, i.e.,
## N
v
## :
={u∈V \{v}: (u,v)∈E}.(24)
Each aggregation layer in (23) enables each node to receive
information  about  nodes  which  are  one  more  hop  away  of
itself.  It  is  clear  from  the  proposed  graph  construction  in
Section  IV-A  that  usingL≥2layers  can  propagate  infor-
mation  from  each  node  to  every  other  node  in  the  graph.
AfterLlayers,  each  node  will  have  a  final  feature  vector
s
v
## :
## =y
## L
v
## ∈R
## F
## L
,  which  we  refer  to  as  itsnode  embedding.
Note  that  as  the  graph  edge  weights  depend  on  the  channel
gains, implementing the GNN and deriving the node embed-
dings requires either iterative message passing among UEs and
APs, or having a global entity, which has access to the entire
set of channel gains across the network and is able to derive
the node embeddings in a centralized manner.
We  use  the  aforementioned  architecture  as  the  parame-
terization  for  the  primal  power  control  and  user  selection
policies. In particular, we use asingleGNN as abackbone, i.e.,
feature extractor, which derives the node embeddings that are
subsequently used byboththe power control and user selection
policies in parallel. Such embeddings have been shown to pro-
vide  semantically-meaningful  information  when  trained  and
evaluated  on  wireless  power  allocation  problems  [17],  [26].
This helps significantly reduce the total number of parameters
as  opposed  to  having  a  separate,  independent  GNN  for  each
of the two RRM policies. More precisely, afterLaggregation
layers as in (23), and obtaining the resulting node embeddings
for  all  the  nodes  in  the  graph,  i.e.,{s
v
## }
v∈V
,  we  define  the
power control and user selection policies as follows:
•Power  control.For  eachAP
i
,i∈ {1,...,m},  we  derive
its transmit power level as
p
i
## (H) =P
max
## ·σ
## 
## 
## 1
## |R
i
## |
b
## T
p
## ∑
j∈R
i
s
j
## 
## 
## ,(25)
whereσ(·)denotes  the  sigmoid  functionσ(x)  =
## 1
## 1+e
## −x
## ,
andb
p
## ∈R
## F
## L
is  a  parameter  vector  mapping  the  average
node embeddings of the users associated toAP
i
to a scalar,
which is then converted to its allocated transmit power. It is
evident  from  (25)  that  the  resulting  allocated  power  levels
satisfy the transmit power constraintp
i
## (H)∈[0,P
max
## ].
•User selection.For eachAP
i
,i∈{1,...,m}with the set of
associated usersR
i
, theestimateduser selection probability
for userUE
j
,j∈R
i
is derived as
γ
j
(H) =Softmax
## R
i
## (
b
## T
γ
s
j
## /τ
## )
## =
exp
## (
b
## T
γ
s
j
## /τ
## )
## ∑
k∈R
i
exp
## (
b
## T
γ
s
k
## /τ
## )
## ,(26)
whereb
γ
## ∈R
## F
## L
is  a  parameter  vector  andτ∈R
## +
denotes  atemperaturehyperparameter.  Using  the  Softmax
operation in (26) ensures that
## ∑
j∈R
i
γ
j
(H) = 1. However,
this  will  lead  tosoftscheduling  decisions,  as  (26)  effec-
tively  converts  the  user  node  embeddings  to  a  scheduling
probability distribution over the set of users associated with
each AP. One way to satisfy thehardscheduling constraint
γ
j
(H)∈{0,1}is to use a small-enough temperatureτ→0,
which in turn “cools” the resulting distribution and reduces
its entropy, mimicking anarg maxoperation, i.e.,
γ
j
## (H)
τ→0
## −−−→I
## (
b
## T
γ
s
j
= max
k∈R
i
b
## T
γ
s
k
## )
## ,(27)
whereI(·)denotes  the  indicator  function.  Such  low  tem-
perature  values,  however,  might  lead  to  unstable  gradients
when  updating  the  policy  parameters  as  in  (18).  In  this
paper,  we  use  a  more  stable  alternative,  which  is  to  treat
the  values  of{γ
j
## (H)}
j∈R
i
in  (26)  as  a  categorical  user
scheduling  distribution.  Then,  we  sample  a  user  based  on
this probability distribution (i.e., eachAP
i
selects one user
fromR
i
to  serve  at  each  step,  with  the  probability  of
selectingUE
j
## ,j∈ R
i
,given  byγ
j
(H)in  (26)),  leading
to the binary/hard user scheduling decisions{ˆγ
j
## (H)}
j∈R
i
## .
This  allows  us  to  replace  the  user  selection  policy  update
in (18) with apolicy gradientupdate [15],
θ
γ
k+1
## =θ
γ
k
## +η
γ
## ˆ
## E
## H
## [
## (
λ
## T
## ˆ
f(H)
## )
## ∇
θ
γ
logπ
γ,
## ˆ
γ
## (H)
## ]
## ,
## (28)
where
## ˆ
f(H) =f(H,p(H),
## ˆ
γ(H))represents  the  observed
performance function, andπ
γ,
## ˆ
γ
(H)is defined as
π
γ,
## ˆ
γ
## (H)
## :
## =
m
## ∏
i=1
## ∏
j∈R
i
γ
j
## (H)
## ˆγ
j
## (H)
## ,(29)
which  represents  the  joint  probability  of  the  selected  users
by  all  the  APs  across  the  network.  Such  updates  form
the  basis  for  theREINFORCEmethod  in  the  reinforce-
ment  learning  literature  [48]–[50].  We  leave  other  choices
for  implementing  the  user  selection  policy  that  may  also
avoid potentially high variances of policy gradients (e.g., an
annealing  schedule  for  the  temperature  hyperparameter,  or
using  the  Gumbel-Softmax  distribution  and  the  reparame-
terization trick [51], [52]) for future work.
## V.  EXPERIMENTALEVALUATION
## A.  Wireless Network Settings
We consider wireless networks withm∈{4,6,8,10}APs
andn∈ {40,60,80,100}UEs,  dropped  randomly  within
a  500m×500m  square  area.  We  drop  the  APs  and  UEs
uniformly  at  random  within  the  network  area,  and  ensure
minimum pairwise distances of 35m and 10m for each AP-AP

## 8
and  AP-UE  pair,  respectively.  The  long-term  channel  model
consists  of  a  log-normal  shadowing  component  with  7  dB
standard deviation, as well as a standard dual-slope path-loss
model [53], [54], which defines the path-loss at distancedas
PL(d) =
## {
## K
## 0
d
α
## 1
ifd≤d
bp
## ,
## K
## 0
d
α
## 2
d
α
## 2
## −α
## 1
bp
o.w.
## (30)
In  (30),  we  setK
## 0
=  39dB,d
bp
## =  100m,α
## 1
=  2,  and
α
## 2
= 4. We also model the short-term Rayleigh fading using
the  sum  of  sinusoids  (SoS)  technique  [55]  with  a  pedestrian
speed  of  1m/s.  The  bandwidth  is  set  to  10  MHz,  the  noise
power  spectral  density  is  assumed  to  be−174  dBm/Hz,  and
the maximum transmit power is taken to beP
max
= 10dBm.
We adopt a max-SINR user association strategy [56], where
the  set  of  users  associated  to  eachAP
i
,i∈ {1,...,m},  is
defined as
## R
i
## =
## {
j∈{1,...,n}:i= argmax
i
## ′
## ∈{1,...,m}
## |h
## `
i
## ′
j
## |
## 2
## }
## ,(31)
whereh
## `
i
## ′
j
denotes  the  long-term  channel  gain  between  be-
tweenAP
i
## ′
and  userUE
j
.  Note  that  max-SINR  association
may be suboptimal in certain scenarios, especially in the pres-
ence  of  load-balancing  issues  across  different  APs.  Learning
optimal  user-AP  association  strategies  using  GNN  architec-
tures  is,  in  and  of  itself,  an  interesting  resource  allocation
research  problem,  where  the  decisions  are  made  over  longer
periods of time as opposed to the RRM problems considered
in this paper. We leave studying such learning-based user-AP
association algorithms as future work.
Once user association is complete, each configuration is run
for 200 time steps, with each time step representing 1ms. We
use the first 100 time steps as a warm-up period to stabilize the
user rates, in which all APs use full transmit powerP
max
and
serve their associated users in a round-robin fashion, and we
then use the secondT= 100time steps to train and evaluate
the  models.  Note  that  given  the  aggregate  time  horizon  of
200ms that we consider, the slow speed of the users (resulting
in  a  total  of  20cm  displacement  per  user),  and  the  large
network area, the impact on the user positions and, therefore,
the  user-AP  association  is  negligible.  Therefore,  we  assume
that the user-AP association does not change over the course
of the 200 time steps under study for each configuration.
## B.  Learning Parameters
In  order  to  implement  the  primal  RRM  policies  using  a
GNN  parameterization,  we  use  the  local  extremum  operator
proposed in [57], where the aggregation layer (23) is given by
y
l
v
## =μ
## 
## 
y
l−1
v
θ
l
## 1
## +
## ∑
u:(u,v)∈E
w(u,v)
## (
y
l−1
v
θ
l
## 2
## −y
l−1
u
θ
l
## 3
## )
## 
## 
## .
## Here,θ
l
## 1
## ,θ
l
## 2
, andθ
l
## 3
are learnable parameters, all inR
## F
l−1
## ×F
l
## ,
andμ(·)represents  a  LeakyReLU  non-linearity  (with  a  neg-
ative  slope  of10
## −2
).  Note  that  with  the  aforementioned
GNN  parameterization,  the  sets  of  parameters  for  the  power
control   and   user   selection   policies   are   given   byθ
p
## =
## (
## {θ
l
## 1
## ,θ
l
## 2
## ,θ
l
## 3
## }
## L
l=1
## ,b
p
## )
andθ
γ
## =
## (
## {θ
l
## 1
## ,θ
l
## 2
## ,θ
l
## 3
## }
## L
l=1
## ,b
γ
## )
,  re-
spectively. We useL= 2hidden layers, each with 64 features,
i.e.,F
## 1
## =F
## 2
= 64, and we set the temperature hyperparameter
for the user selection policy toτ= 10.
We  use  the  normalized  channel  gains  in  dB  to  determine
the edge weights. In particular, for a given channel matrixH
and for a signal/interference elementh
ij
inH, we define the
edge weight functione(·)as
e(h
ij
## ) =
log
## (
## P
max
## |h
ij
## |
## 2
## /N
## )
## (
## ∑
m
i
## ′
## =1
## ∑
n
j
## ′
## =1
[log (P
max
## |h
i
## ′
j
## ′
## |
## 2
## /N)]
## 2
## )
## 1/2
## .(32)
As for the initial node features, we use a scalar feature for
each node, i.e.,F
## 0
= 1, and set it to theproportional-fairness
(PF)ratio  of  the  corresponding  user.  In  particular,  at  each
time  stept,  for  each  userUE
j
,j∈ {1,...,n},  we  define
the  initial  node  feature  vector  of  nodejat  that  time  step  as
y
## 0
j
(t) = [PF
j
(t)], where
## PF
j
## (t)
## :
## =
## ˆ
f
j
## (t)/
## ̄
f
j
## (t).(33)
## In (33),
## ˆ
f
j
(t)denotes theestimatedrate of userUE
j
at time
stept, defined as
## ˆ
f
j
(t) = log
## 2
## (
## 1 +
## P
max
## ∣
## ∣
h
## [j]j
## ∣
## ∣
## 2
## N+P
max
## ∑
m
i=1, i6=[j]
## |h
ij
## |
## 2
## )
## ,(34)
and
## ̄
f
j
(t)denotes theexponential moving-average rateof user
## UE
j
at time stept, which is recursively updated as
## ̄
f
j
## (t) = (1−β)
## ̄
f
j
## (t−1) +βf
j
## (t),(35)
withf
j
(t)denoting  the  actual  achieved  rate  of  the  user  at
time  stept,  andβ∈[0,1]denoting  the  inverse  averaging
window length. In our experiments, we setβ= 0.05. Resource
management based on the PF ratios have been proven to lead
to fair resource allocation decisions across the network [58].
We  utilize  a  sum-rate  network  utility  functionU(x)  =
## ∑
n
i=1
x
i
, set the minimum capacity tof
i,min
= 1bps/Hz for
all users in all scenarios, and use a value ofα= 10
## −2
as the
slack norm regularization parameter.
As  mentioned  in  Remark  3  and  Appendix  B,  to  make  the
learned  policies  generalizable,  we  train  the  GNN  parameters
over afamilyof configurations. In particular, during training,
we  use  256  training  configurations  and  128  validation  con-
figurations. We train the primal and dual parameters/variables
over  a  total  of  400  epochs  using  a  batch  size  of  64.  After
each training epoch, we evaluate the trained RRM policies on
the  128  validation  configurations  and  save  the  policies  that
lead  to  the  highest  5
th
percentile  rate.  During  the  evaluation
phase,  we  test  the  saved  policies  on  a  separate  family  of
128 test configurations. We initialize the primal RRM policy
learning rates asη
p
## =η
γ
## = 10
## −3
and the rest of the learning
rates  asη
x
## =η
z
## =η
λ
## =η
μ
=  1.  Every  50  epochs,  we
decrease  all  of  the  learning  rates  by
## 1
## 2
.  We  implement  the
entire  training  and  evaluation  procedures  using  the  PyTorch
Geometric library [59].
## 2
## 2
Our  code  is  available  athttps://github.com/navid-naderi/
Resilient_RRM_GNN.

## 9
## 681012
Number of AP-UE pairs (m = n)
## 2.0
## 2.1
## 2.2
## 2.3
## 2.4
Mean rate (bps/Hz)
## Proposed
## WCGCN [24]
## REGNN [25]
## (a)
## 681012
Number of AP-UE pairs (m = n)
## 0.32
## 0.34
## 0.36
## 0.38
## 0.40
## 0.42
## 0.44
## 0.46
## 0.48
## 5
th
percentile rate (bps/Hz)
## Proposed
## WCGCN [24]
## REGNN [25]
## (b)
Fig. 2: Power control comparison of the proposed method with GNN-based baselines in terms of (a) mean rate and (b) 5
th
percentile rate for networks with
m=n∈ {6,8,10,12}AP-UE pairs, where for each scenario,mandnwere the same during training and evaluation.
## C.  Baseline Methods
We   consider   two   state-of-the-art   unsupervised   learning-
based    baselines    using    GNN    parameterizations,    namely
WCGCN  [24]  and  REGNN  [25],  for  the  problem  of  power
control.  We  also  compare  the  performance  of  our  proposed
method under joint power control and user selection with three
non-learning-based baselines, namely full reuse (where all APs
transmit with full power at each time step), WMMSE [4], and
ITLinQ [7], [60]. For the latter baselines, we use a PF-based
user  selection  policy,  where  at  each  time  step,  for  each  AP,
the associated user with the maximum PF ratio is selected.
D.  Performance on Identical Training and Evaluation Settings
In this section, for the learning-based methods, the evalua-
tion results for any wireless network size (i.e., the number of
APs and UEs) are based on the models trained with the same
wireless network size.
1)  Power  Control  Only  (m=n):We  first  consider
networks with equal numbers of APs and UEs, in which user
selection  decisions  are  trivial,  as  only  one  user  is  associated
to each AP. Therefore, the RRM problem boils down to power
control.  Figure  2  shows  the  performance  of  our  proposed
method  compared  to  the  GNN-based  baseline  algorithms  for
networks  withm=n∈ {6,8,10,12}AP-UE  pairs.  As  the
figure shows, thanks to the resilient formulation, our proposed
method  is  able  to  outperform  both  GNN-based  baselines  in
terms of the mean and 5
th
percentile rates.
2)  Joint Power Control and User Selection (m < n):Fig-
ure 3 compares the performance of the proposed method and
the non-learning-based baseline methods in terms of mean and
## 5
th
percentile  rates  for  networks  withm∈ {4,6,8,10}APs
andn= 40UEs. As the results show, while underperforming
ITLinQ  and  WMMSE  in  terms  of  mean  rate,  the  proposed
method  significantly  outperforms  all  baselines  in  terms  of
the  5
th
percentile  rate.  This  demonstrates  how  the  resilient
formulation of the RRM problem leads to a considerably fairer
resource  allocation  across  all  the  users,  balancing  the  rates
achieved by “cell-center” and “cell-edge” users.
To  cast  more  light  on  the  role  of  the  slack  variable  in  the
primal-dual learning process, Figure 4 illustrates the evolution
of  the  average  slack  variable  during  the  training  procedure
for  different  values  ofm.  As  the  number  of  APs,  i.e.,m,
increases,  each  of  then= 40users  has  a  higher  probability
of being served by a closer AP, hence the network will be less
interference-limited.  This  is  precisely  reflected  in  Figure  4,
where the average slack variable converges to a smaller value
for  networks  with  a  larger  number  of  APs,  hence  leading  to
stricter minimum-capacity requirements.
E.  Transferability to Larger Network Sizes
While  the  results  in  Section  V-D  demonstrated  the  per-
formance  of  the  proposed  method  for  similar  training  and
evaluation network sizes, as we mentioned in Section IV, one
of the main benefits of GNNs is theirsize invariance. In other
words, a GNN trained on a given network size can be evaluated
on  any  arbitrary  network  size.  Thus,  here  we  evaluate  the
transferabilityof the trained RRM policies, i.e., how policies
trained on smaller networks perform in larger configurations.
In  Figure  5,  we  consider  the  RRM  policies  trained  on
networks  withm= 4APs  andn= 40UEs.  Once  training
is  complete,  we  then  freeze  those  policies,  i.e.,  keep  their
parameters  unchanged,  and  evaluate  them  on  networks  with
n∈{40,60,80,100}UEs andm=n/10APs. As the figure
shows,  the  proposed  method  transfers  significantly  well  to
graphs  of  more  than  twice  the  size,  maintaining  its  5
th
per-
centile rate gains over the baseline methods. This demonstrates
the  inherent  capability  of  GNN  parameterizations  that  make
the  resulting  models  insensitive  to  the  underlying  network
size,  as  opposed  to  regular  DNN-based  parameterizations,
which become unusable if the network size during execution

## 10
## 46810
Number of APs (m)
## 0.3
## 0.4
## 0.5
## 0.6
## 0.7
Mean rate (bps/Hz)
## Proposed
ITLinQ
## Full Reuse
## WMMSE
## (a)
## 46810
Number of APs (m)
## 0.01
## 0.02
## 0.03
## 0.04
## 0.05
## 0.06
## 0.07
## 0.08
## 0.09
## 5
th
percentile rate (bps/Hz)
## Proposed
ITLinQ
## Full Reuse
## WMMSE
## (b)
Fig.  3:  Comparison  of  the  proposed  method  with  non-learning-based  baselines  in  terms  of  (a)  mean  rate  and  (b)  5
th
percentile  rate  for  networks  with
m∈ {4,6,8,10}APs andn= 40UEs, where for each scenario, the value ofmwas kept fixed during training and evaluation.
## 050100150200250300350400
Training epoch
## 0.0
## 0.1
## 0.2
## 0.3
## 0.4
## 0.5
## 0.6
## 0.7
Average slack (
z
) (bps/Hz)
m = 4
m = 6
m = 8
m = 10
Fig.  4:  Evolution  of  the  average  slack  variable  during  training  for  networks
withm∈ {4,6,8,10}APs andn= 40UEs.
is  different  from  the  ones  on  which  the  policies  have  been
trained.
F.  Interpretation of Slack Values as a Function of Underlying
## Network Conditions
Our  main  motivation  for  the  resilient  formulation  of  the
RRM  problem  was  to  learn  RRM  policies  that  adaptively
relax the minimum-capacity constraints for users that are not
in  desirable  channel  conditions.  To  verify  that  the  trained
policies have indeed learned such relaxations properly, we can
visualize the learned slack variables as a function of network
conditions for each user in the training set.
To that end, we consider the primal-dual training procedure
in  networks  withm=  4APs,  andn=  40UEs.  For  each
userUE
j
,j∈ {1,...,n},in  each  configuration,  we  retrieve
its  final  slack  levelz
j
,  alongside  three  other  quantities  that
reflect its channel conditions, namely:
•its large-scale signal-to-noise (SNR),P
max
## ∣
## ∣
## ∣
h
## `
## [j]j
## ∣
## ∣
## ∣
## 2
## /N;
•its  dominant  large-scale  interference-to-noise  ratio  (INR),
max
i6=[j]
## P
max
## ∣
## ∣
h
## `
ij
## ∣
## ∣
## 2
/N; and,
•its  dominant  large-scale  signal-to-interference  ratio  (SIR),
## ∣
## ∣
## ∣
h
## `
## [j]j
## ∣
## ∣
## ∣
## 2
## /max
i6=[j]
## ∣
## ∣
h
## `
ij
## ∣
## ∣
## 2
## .
Figure 6a shows a scatter plot of the slack values as a func-
tion of the large-scale SIR in dB, normalized as in (32). As the
figure shows, the slack values have a general downward trend
with  increased  SIR,  which  is  as  expected:  users  with  higher
large-scale SIR levels have more favorable channel conditions
and,  therefore,  need  less  relaxation  for  their  corresponding
minimum-capacity constraints. Moreover, Figure 6b illustrates
an interpolated heatmap of the slack value as a function of the
normalized SNR and dominant INR levels. The learned slack
values are generally largest around the origin (low SNR levels)
or  the  identity  line  (low  SIR  levels),  which  shows  how  the
resilient formulation of the RRM problem provides a granular
control over the minimum-capacity requirements for different
users across the network.
## VI.  CONCLUDINGREMARKS
We considered the problem of downlink power control and
user selection in wireless interference networks with multiple
interfering access points (APs), which intend to serve multiple
users. To balance fairness across users while maximizing their
average achieved rate, we formulated a constrained optimiza-
tion  problem  with  per-user  minimum-capacity  requirements.
We  showed  how  the  aforementioned  radio  resource  man-
agement  (RRM)  policies  can  be  maderesilientthrough  the
introduction  of  slack  variables,  which  relax  the  minimum-
capacity constraints for users in poor network conditions. We
reformulated the problem in the Lagrangian dual domain and
introduced parameterizations for the RRM policies to resolve
the  challenge  of  infinite-dimensional  functional  optimization.
We specifically used a graph neural network (GNN) parameter-
ization for the RRM policies, and we proposed a primal-dual

## 11
## (4, 40)(6, 60)(8, 80)(10, 100)
Network size (m, n)
## 0.22
## 0.24
## 0.26
## 0.28
## 0.30
## 0.32
## 0.34
## 0.36
## 0.38
Mean rate (bps/Hz)
Proposed (Trained on (m, n) = (4, 40))
ITLinQ
## Full Reuse
## WMMSE
## (a)
## (4, 40)(6, 60)(8, 80)(10, 100)
Network size (m, n)
## 0.02
## 0.03
## 0.04
## 0.05
## 0.06
## 5
th
percentile rate (bps/Hz)
Proposed (Trained on (m, n) = (4, 40))
ITLinQ
## Full Reuse
## WMMSE
## (b)
Fig.  5:  Transferability  of  the  proposed  method,  where  the  model  trained  on  networks  withm= 4APs  andn= 40UEs  is  evaluated  on  larger  network
configurations. The transferability performance of the proposed method is compared with non-learning-based baselines in terms of (a) mean rate and (b) 5
th
percentile rate.
## 0.000.010.020.030.040.050.060.070.08
Normalized SIR (dB)
## 0.0
## 0.2
## 0.4
## 0.6
## 0.8
## 1.0
## Slack (
z
) (bps/Hz)
## (a)
## 0.000.020.040.060.080.10
Normalized SNR (dB)
## 0.00
## 0.02
## 0.04
## 0.06
## 0.08
## 0.10
Normalized dominant INR (dB)
## 0.0
## 0.2
## 0.4
## 0.6
## 0.8
## 1.0
## Slack (
z
) (bps/Hz)
## (b)
Fig. 6: (a) Scatter plot of the per-user slack values versus the normalized signal-to-interference ratio (SIR) levels, and (b) heatmap of (interpolated) per-user
slack  values  as  a  function  of  the  normalized  signal-to-noise  ratio  (SNR)  and  the  dominant  interference-to-noise  ratio  (INR).  Both  plots  are  based  on  final
slack  values  for  the  proposed  model  trained  on  networks  withm= 4APs  andn= 40UEs.  The  SIR  in  (a)  and  the  dominant  INR  in  (b)  reflect  only  the
strongest interferer at each user. The SNR, INR, and SIR values are calculated based on the long-term fading states.
approach to train the GNN parameters, as well as the remain-
ing primal and dual variables, via iterative stochastic gradient
updates. Experimental results demonstrated the superiority of
our proposed algorithm compared to baseline methods in terms
of the trade-off between average and 5
th
percentile user rates,
even in scenarios where the network size during evaluation was
more than twice as large as the ones seen during training. We
further showed how the resulting slack variables adapt them-
selves  to  the  underlying  network  configuration,  increasing  in
value—thereby  relaxing  the  minimum-capacity  constraints—
for users with unfavorable channel conditions.
In  this  work,  we  assumed  that  we  have  access  to  the  full
channel  state  information  across  the  network  to  accurately
calculate the Shannon capacity values. It would be interesting
to  study  how  our  proposed  method  can  be  implemented  in
the real world, using noisy and/or quantized values of channel
gains, attained through, e.g., periodic channel quality indicator
(CQI)  feedback.  We  leave  such  practical  considerations  for
transferring  our  method  to  real-world  wireless  networks  as
future work.
## REFERENCES
[1]  N.  Naderializadeh,  M.  Eisen,  and  A.  Ribeiro,  “Wireless  power  control
via counterfactual optimization of graph neural networks,” in2020 IEEE

## 12
21st International Workshop on Signal Processing Advances in Wireless
Communications (SPAWC).    IEEE, 2020, pp. 1–5.
[2]  N. NaderiAlizadeh, M. Eisen, and A. Ribeiro, “Adaptive wireless power
allocation  with  graph  neural  networks,”  inICASSP  2022-2022  IEEE
International  Conference  on  Acoustics,  Speech  and  Signal  Processing
(ICASSP).    IEEE, 2022, pp. 5213–5217.
[3]  R. Madan, J. Borran, A. Sampath, N. Bhushan, A. Khandekar, and T. Ji,
“Cell association and interference coordination in heterogeneous LTE-A
cellular networks,”IEEE Journal on Selected Areas in Communications,
vol. 28, no. 9, pp. 1479–1489, 2010.
[4]  Q. Shi, M. Razaviyayn, Z.-Q. Luo, and C. He, “An iteratively weighted
MMSE  approach  to  distributed  sum-utility  maximization  for  a  MIMO
interfering broadcast channel,”IEEE Transactions on Signal Processing,
vol. 59, no. 9, pp. 4331–4340, 2011.
[5]  W. Yu, T. Kwon, and C. Shin, “Multicell coordination via joint schedul-
ing, beamforming, and power spectrum adaptation,”IEEE Transactions
on Wireless Communications, vol. 12, no. 7, pp. 1–14, 2013.
[6]  X. Wu, S. Tavildar, S. Shakkottai, T. Richardson, J. Li, R. Laroia, and
A. Jovicic, “FlashLinQ: A synchronous distributed scheduler for peer-to-
peer ad hoc networks,”IEEE/ACM Transactions on Networking, vol. 21,
no. 4, pp. 1215–1228, 2013.
[7]  N.  Naderializadeh  and  A.  S.  Avestimehr,  “ITLinQ:  A  new  approach
for spectrum sharing in device-to-device communication systems,”IEEE
Journal on Selected Areas in Communications, vol. 32, no. 6, pp. 1139–
## 1151, 2014.
[8]  X.  Yi  and  G.  Caire,  “ITLinQ+:  An  improved  spectrum  sharing  mech-
anism  for  device-to-device  communications,”  in2015  49th  Asilomar
Conference on Signals, Systems and Computers.   IEEE, 2015, pp. 1310–
## 1314.
[9]  L.  Song,  Y.  Li,  and  Z.  Han,  “Game-theoretic  resource  allocation  for
full-duplex communications,”IEEE Wireless Communications, vol. 23,
no. 3, pp. 50–56, 2016.
[10]  K.  Shen  and  W.  Yu,  “FPLinQ:  A  cooperative  spectrum  sharing  strat-
egy for device-to-device communications,” in2017 IEEE International
Symposium on Information Theory (ISIT).   IEEE, 2017, pp. 2323–2327.
[11]  Z.-Q. Luo and S. Zhang, “Dynamic spectrum management: Complexity
and  duality,”IEEE  Journal  of  Selected  Topics  in  Signal  Processing,
vol. 2, no. 1, pp. 57–73, 2008.
[12]  Y.-F.  Liu  and  Y.-H.  Dai,  “On  the  complexity  of  joint  subcarrier  and
power  allocation  for  multi-user  OFDMA  systems,”IEEE  Transactions
on Signal Processing, vol. 62, no. 3, pp. 583–596, 2013.
[13]  Y. Shen, J. Zhang, S. Song, and K. B. Letaief, “AI empowered resource
management for future wireless networks,” in2021 IEEE International
Mediterranean  Conference  on  Communications  and  Networking  (Med-
itCom).    IEEE, 2021, pp. 252–257.
[14]  H.  Sun,  X.  Chen,  Q.  Shi,  M.  Hong,  X.  Fu,  and  N.  D.  Sidiropoulos,
“Learning  to  optimize:  Training  deep  neural  networks  for  wireless
resource  management,”  in2017  IEEE  18th  International  Workshop
on Signal Processing Advances in Wireless Communications (SPAWC).
IEEE, 2017, pp. 1–6.
[15]  M. Eisen, C. Zhang, L. F. Chamon, D. D. Lee, and A. Ribeiro, “Learning
optimal resource allocations in wireless systems,”IEEE Transactions on
Signal Processing, vol. 67, no. 10, pp. 2775–2790, 2019.
[16]  Z.  Wang,  M.  Eisen,  and  A.  Ribeiro,  “Unsupervised  learning  for  asyn-
chronous  resource  allocation  in  ad-hoc  wireless  networks,”  inICASSP
2021-2021  IEEE  International  Conference  on  Acoustics,  Speech  and
Signal Processing (ICASSP).    IEEE, 2021, pp. 8143–8147.
[17]  N.  Naderializadeh,  “Contrastive  self-supervised  learning  for  wireless
power  control,”  inICASSP  2021-2021  IEEE  International  Conference
on  Acoustics,  Speech  and  Signal  Processing  (ICASSP).IEEE,  2021,
pp. 4965–4969.
[18]  B. Song, H. Sun, W. Pu, S. Liu, and M. Hong, “To supervise or not to
supervise:  How  to  effectively  learn  wireless  interference  management
models?”  in2021  IEEE  22nd  International  Workshop  on  Signal  Pro-
cessing Advances in Wireless Communications (SPAWC).    IEEE, 2021,
pp. 211–215.
[19]  N.  Naderializadeh,  “Wireless  link  scheduling  via  graph  representation
learning:  A  comparative  study  of  different  supervision  levels,”arXiv
preprint arXiv:2110.01722, 2021.
[20]  A.  Doshi,  S.  Yerramalli,  L.  Ferrari,  T.  Yoo,  and  J.  G.  Andrews,  “A
deep  reinforcement  learning  framework  for  contention-based  spectrum
sharing,”IEEE Journal on Selected Areas in Communications, 2021.
[21]  N. Naderializadeh, J. J. Sydir, M. Simsek, and H. Nikopour, “Resource
management  in  wireless  networks  via  multi-agent  deep  reinforcement
learning,”IEEE  Transactions  on  Wireless  Communications,  vol.  20,
no. 6, pp. 3507–3523, 2021.
[22]  I. Nikoloska and O. Simeone, “Fast power control adaptation via meta-
learning  for  random  edge  graph  neural  networks,”  in2021  IEEE  22nd
International  Workshop  on  Signal  Processing  Advances  in  Wireless
Communications (SPAWC).    IEEE, 2021, pp. 146–150.
[23]  S.  He,  S.  Xiong,  Y.  Ou,  J.  Zhang,  J.  Wang,  Y.  Huang,  and  Y.  Zhang,
“An  overview  on  the  application  of  graph  neural  networks  in  wireless
networks,”IEEE Open Journal of the Communications Society, 2021.
[24]  Y. Shen, Y. Shi, J. Zhang, and K. B. Letaief, “Graph neural networks for
scalable radio resource management: Architecture design and theoretical
analysis,”IEEE Journal on Selected Areas in Communications, vol. 39,
no. 1, pp. 101–115, 2020.
[25]  M.  Eisen  and  A.  Ribeiro,  “Optimal  wireless  resource  allocation  with
random  edge  graph  neural  networks,”IEEE  Transactions  on  Signal
Processing, vol. 68, pp. 2977–2991, 2020.
[26]  M.  Lee,  G.  Yu,  and  G.  Y.  Li,  “Graph  embedding-based  wireless  link
scheduling with  few  training samples,”IEEE Transactions  on Wireless
Communications, vol. 20, no. 4, pp. 2282–2294, 2020.
[27]  Z. Zhao, G. Verma, C. Rao, A. Swami, and S. Segarra, “Link scheduling
using graph neural networks,”IEEE Transactions on Wireless Commu-
nications, 2022.
[28]  Z.  Wang,  M.  Eisen,  and  A.  Ribeiro,  “Learning  decentralized  wireless
resource allocations with graph neural networks,”IEEE Transactions on
Signal Processing, vol. 70, pp. 1850–1863, 2022.
[29]  I. Nikoloska and O. Simeone, “Modular meta-learning for power control
via random edge graph neural networks,”IEEE Transactions on Wireless
Communications, vol. 22, no. 1, pp. 457–470, 2022.
[30]  L.  F.  Chamon,  A.  Amice,  S.  Paternain,  and  A.  Ribeiro,  “Resilient
control: Compromising to adapt,” in59th IEEE Conference on Decision
and Control (CDC).    IEEE, 2020, pp. 5703–5710.
[31]  L.  F.  Chamon,  S.  Paternain,  and  A.  Ribeiro,  “Counterfactual  program-
ming  for  optimal  control,”  inLearning  for  Dynamics  and  Control.
PMLR, 2020, pp. 235–244.
[32]  X. Liu, E. K. P. Chong, and N. B. Shroff, “Opportunistic transmission
scheduling   with   resource-sharing   constraints   in   wireless   networks,”
IEEE  Journal  on  Selected  Areas  in  Communications,  vol.  19,  no.  10,
pp. 2053–2064, 2001.
[33]  X. Wang, T. Chen, X. Chen, X. Zhou, and G. B. Giannakis, “Dynamic
resource  allocation  for  smart-grid  powered  mimo  downlink  transmis-
sions,”IEEE  Journal  on  Selected  Areas  in  Communications,  vol.  34,
no. 12, pp. 3354–3365, 2016.
[34]  J.-A.  Bazerque  and  G.  B.  Giannakis,  “Distributed  scheduling  and  re-
source  allocation  for  cognitive  ofdma  radios,”Mobile  Networks  and
Applications, vol. 13, no. 5, pp. 452–462, 2008.
[35]  X.   Wang   and   G.   B.   Giannakis,   “Resource   allocation   for   wireless
multiuser  ofdm  networks,”IEEE  Transactions  on  Information  theory,
vol. 57, no. 7, pp. 4359–4372, 2011.
[36]  M.  J.  Neely,  “Stochastic  network  optimization  with  application  to
communication and queueing systems,”Synthesis Lectures on Commu-
nication Networks, vol. 3, no. 1, pp. 1–211, 2010.
[37]  M. J. Neely, E. Modiano, and C. E. Rohrs, “Dynamic power allocation
and  routing  for  time  varying  wireless  networks,”  inIEEE  INFOCOM
-  Twenty-second  Annual  Joint  Conference  of  the  IEEE  Computer
and  Communications  Societies  (IEEE  Cat.  No.  03CH37428),  vol.  1.
IEEE, 2003, pp. 745–755.
[38]  L.  Li  and  A.  J.  Goldsmith,  “Capacity  and  optimal  resource  allocation
for  fading  broadcast  channels.  ii.  outage  capacity,”IEEE  Transactions
on Information Theory, vol. 47, no. 3, pp. 1103–1127, 2001.
[39]  T.  Lan,  D.  Kao,  M.  Chiang,  and  A.  Sabharwal,  “An  axiomatic  theory
of  fairness  in  network  resource  allocation,”  in2010  Proceedings  IEEE
INFOCOM, 2010, pp. 1–9.
[40]  A.  Ribeiro,  “Optimal  resource  allocation  in  wireless  communication
and  networking,”EURASIP  Journal  on  Wireless  Communications  and
Networking, vol. 2012, no. 1, pp. 1–19, 2012.
[41]  K.  Hornik,  M.  Stinchcombe,  and  H.  White,  “Multilayer  feedforward
networks are universal approximators,”Neural Networks, vol. 2, no. 5,
pp. 359–366, 1989.
[42]  J. Bruna, W. Zaremba, A. Szlam, and Y. LeCun, “Spectral networks and
locally connected networks on graphs,”arXiv preprint arXiv:1312.6203,
## 2013.
[43]  M.  Henaff,  J.  Bruna,  and  Y.  LeCun,  “Deep  convolutional  networks  on
graph-structured data,”arXiv preprint arXiv:1506.05163, 2015.
[44]  M. Defferrard, X. Bresson, and P. Vandergheynst, “Convolutional neural
networks  on  graphs  with  fast  localized  spectral  filtering,”Advances  in
Neural Information Processing Systems, vol. 29, 2016.
[45]  M. M. Bronstein, J. Bruna, Y. LeCun, A. Szlam, and P. Vandergheynst,
“Geometric deep learning: Going beyond Euclidean data,”IEEE Signal
Processing Magazine, vol. 34, no. 4, pp. 18–42, 2017.

## 13
[46]  N.  Keriven  and  G.  Peyr
## ́
e,  “Universal  invariant  and  equivariant  graph
neural networks,”Advances in Neural Information Processing Systems,
vol. 32, 2019.
[47]  C.  Geng,  N.  Naderializadeh,  A.  S.  Avestimehr,  and  S.  A.  Jafar,  “On
the optimality of treating interference as noise,”IEEE Transactions on
Information Theory, vol. 61, no. 4, pp. 1753–1767, 2015.
[48]  R.  J.  Williams,  “Simple  statistical  gradient-following  algorithms  for
connectionist reinforcement learning,”Machine learning, vol. 8, no. 3,
pp. 229–256, 1992.
[49]  R.  S.  Sutton,  D.  McAllester,  S.  Singh,  and  Y.  Mansour,  “Policy  gradi-
ent  methods  for  reinforcement  learning  with  function  approximation,”
Advances in Neural Information Processing Systems, vol. 12, 1999.
[50]  R. S. Sutton and A. G. Barto,Reinforcement learning: An introduction.
MIT press, 2018.
[51]  E.   Jang,   S.   Gu,   and   B.   Poole,   “Categorical   reparameterization
with   Gumbel-Softmax,”   inInternational   Conference   on   Learning
Representations,    2017.    [Online].    Available:    https://openreview.net/
forum?id=rkE3y85ee
[52]  C.  J.  Maddison,  A.  Mnih,  and  Y.  W.  Teh,  “The  concrete  distribution:
A continuous relaxation of discrete random variables,” inInternational
Conference  on  Learning  Representations,  2017.  [Online].  Available:
https://openreview.net/forum?id=S1jE5L5gl
[53]  X. Zhang and J. G. Andrews, “Downlink cellular network analysis with
multi-slope path loss models,”IEEE Transactions on Communications,
vol. 63, no. 5, pp. 1881–1894, 2015.
[54]  J.  G.  Andrews,  X.  Zhang,  G.  D.  Durgin,  and  A.  K.  Gupta,  “Are  we
approaching the fundamental limits of wireless network densification?”
IEEE Communications Magazine, vol. 54, no. 10, pp. 184–190, 2016.
[55]  Y. Li and X. Huang, “The simulation of independent Rayleigh faders,”
IEEE Transactions on Communications, vol. 50, no. 9, pp. 1503–1514,
## 2002.
[56]  H. S. Dhillon, R. K. Ganti, and J. G. Andrews, “Load-aware modeling
and analysis of heterogeneous cellular networks,”IEEE Transactions on
Wireless Communications, vol. 12, no. 4, pp. 1666–1677, 2013.
[57]  E. Ranjan, S. Sanyal, and P. Talukdar, “ASAP: Adaptive structure aware
pooling for learning hierarchical graph representations,”Proceedings of
the AAAI Conference on Artificial Intelligence, vol. 34, no. 04, pp. 5470–
## 5477, 2020.
[58]  P. Viswanath, D. N. C. Tse, and R. Laroia, “Opportunistic beamforming
using dumb antennas,”IEEE transactions on information theory, vol. 48,
no. 6, pp. 1277–1294, 2002.
[59]  M.  Fey  and  J.  E.  Lenssen,  “Fast  graph  representation  learning  with
PyTorch  Geometric,”  inICLR  Workshop  on  Representation  Learning
on Graphs and Manifolds, 2019.
[60]  N. Naderializadeh, O. Orhan, H. Nikopour, and S. Talwar, “Ultra-dense
networks in 5G: Interference management via non-orthogonal multiple
access and treating interference as noise,” in2017 IEEE 86th Vehicular
Technology Conference (VTC-Fall).    IEEE, 2017, pp. 1–6.
[61]  S.   Boyd,   S.   P.   Boyd,   and   L.   Vandenberghe,Convex   optimization.
Cambridge university press, 2004.
## APPENDIXA
## PROOF OFTHEOREM1
For  notational  convenience,  we  begin  by  restating  the  La-
grangian  in  (8)  in  a  more  compact  form.  To  do  so,  we  first
define  the  collected  unparameterized  primal  policies,  primal
variables,  and  dual  variables  as
## ̃
p(H)
## :
=   [p(H);γ(H)],
## ̃
x
## :
=  [x;z],  and
## ̃
λ=  [λ;μ].  Further  defineθ
p
## :
## =  [θ
p
## ;θ
γ
## ]
to  collect  the  RRM  policy  parameters.  We  can  write  the
Lagrangian then as
## L
θ
## (θ
p
## ,
## ̃
x,
## ̃
λ) =F(
## ̃
x)−
## ̃
λ
## T
## G(
## ̃
x;θ
p
## ).(36)
Observe  we  have  further  compacted  the  objective  and  con-
straint  functions  inF(
## ̃
x)
## :
=U(x)−
α
## 2
## ‖z‖
## 2
## 2
andG(
## ̃
x;θ
p
## )
## :
## =
[x−E
## H
[f(H,p(H;θ
p
),γ(H;θ
γ
## ))];f
min
−z−x], respectively.
The  optimal  parameterized  dual  valueD
## ∗
θ
is  given  by  the
solution of the dual problem
## D
## ∗
θ
= min
## ̃
λ
max
θ
p
## ,
## ̃
x
## [
## F(
## ̃
x)−
## ̃
λ
## T
## G(
## ̃
x;θ
p
## )
## ]
## .(37)
Given  the  fact  that
## ̃
p(H;θ
p
)defines  a  subset  of  policies
contained in the unparameterized class of policies in (5), the
inner minimization in (37) can be upper bounded by
## D
## ∗
θ
## ≤min
## ̃
λ
max
## ̃
p,
## ̃
x
## [
## F(
## ̃
x)−
## ̃
λ
## T
## G(
## ̃
x,
## ̃
p)
## ]
## ,(38)
whereG(
## ̃
x,
## ̃
p)
## :
= [x−E
## H
[f(H,p(H),γ(H))];f
min
## −z−x].
The term on the right hand side of (38) indeed constitutes the
unparameterized  dual  problem  in  (7).  Due  to  strong  duality
of  the  original  resilient  RRM  problem  formulation—see  [40,
Theorem  1]—we  know  thatD
## ∗
## =P
## ∗
and  obtain  the  upper
bound onD
## ∗
θ
in (14).
We proceed to derive the lower bound onD
## ∗
θ
. We add and
subtract
## ̃
λ
## T
## G(
## ̃
x,
## ̃
p)to and from the right hand side of (37):
## D
## ∗
θ
= min
## ̃
λ
max
θ
p
## ,
## ̃
x
## {
## [
## F(
## ̃
x)−
## ̃
λ
## T
## G(
## ̃
x,
## ̃
p)
## ]
## −
## [
## ̃
λ
## T
## (G(
## ̃
x;θ
p
## )−G(
## ̃
x,
## ̃
p))
## ]
## }
## (39)
= min
## ̃
λ
max
## ̃
x
## {
## [
## F(
## ̃
x)−
## ̃
λ
## T
## G(
## ̃
x,
## ̃
p)
## ]
## −min
θ
p
## [
## ̃
λ
## T
## (G(
## ̃
x;θ
p
## )−G(
## ̃
x,
## ̃
p))
## ]
## }
## ,
## (40)
where  (40)  is  true  since  the  first  term  on  the  right  hand
side  of  (39)  does  not  involveθ
p
.  Define  the  term∆
θ
## :
## =
## ̃
λ
## T
## (G(
## ̃
x;θ
p
## )−G(
## ̃
x,
## ̃
p)), we can continue (40) as
## D
## ∗
θ
= min
## ̃
λ
max
## ̃
x
## {
## [
## F(
## ̃
x)−
## ̃
λ
## T
## G(
## ̃
x,
## ̃
p)
## ]
## −min
θ
p
## ∆
θ
## }
## (41)
## ≥min
## ̃
λ
max
## ̃
x
## {
## [
## F(
## ̃
x)−
## ̃
λ
## T
## G(
## ̃
x,
## ̃
p)
## ]
## −min
θ
p
## |∆
θ
## |
## }
## .(42)
We proceed to find an upper bound for|∆
θ
## |. Using H
## ̈
older’s
inequality, we can write
## |∆
θ
## |≤
## ∥
## ∥
## ∥
## ̃
λ
## ∥
## ∥
## ∥
## 1
## ‖G(
## ̃
x;θ
p
## )−G(
## ̃
x,
## ̃
p)‖
## ∞
## .(43)
A  further  upper  bound  can  be  made  from  (43)  by  applying
Lipschitz continuity ofGin Assumption 3 to obtain
## |∆
θ
## |≤L
f
## ∥
## ∥
## ∥
## ̃
λ
## ∥
## ∥
## ∥
## 1
## E
## H
## ‖
## ̃
p(H;θ
p
## )−
## ̃
p(H)‖
## ∞
## ,(44)
whereL
f
## :
=  max{L
p
## ,L
γ
}.  To  upper  bound  the  minimum
of|∆
θ
## |overθ
p
,  consider  that
## ̃
p(·;θ
p
)is  a  near-universal
parameterization  of  degree
p
## :
=  max{
p
## ,
γ
## }.  From  (10),
the  parameterized  primal  policy  can  approximate
## ̃
p(H)to  at
least a degree of
p
. From this we obtain
min
θ
p
## |∆
θ
## |≤
p
## L
f
## ∥
## ∥
## ∥
## ̃
λ
## ∥
## ∥
## ∥
## 1
## .(45)
Combining (45) with (42), we have
## D
## ∗
θ
## ≥min
## ̃
λ
max
## ̃
x
## {[
## F(
## ̃
x)−
## ̃
λ
## T
## G(
## ̃
x,
## ̃
p)
## ]
## −
p
## L
f
## ∥
## ∥
## ∥
## ̃
λ
## ∥
## ∥
## ∥
## 1
## }
## (46)
= min
## ̃
λ
max
## ̃
x
## [
## F(
## ̃
x)−
## ̃
λ
## T
## (G(
## ̃
x,
## ̃
p) +
p
## L
f
## 1)
## ]
## ,(47)
where in (47),1denotes the vector of all 1’s and the equality

## 14
holds due to the definition of the`
## 1
-norm and the fact that the
dual variables are non-negative. Since (47) holds for all
## ̃
p, we
have
## D
## ∗
θ
## ≥min
## ̃
λ
max
## ̃
p,
## ̃
x
## [
## F(
## ̃
x)−
## ̃
λ
## T
## (G(
## ̃
x,
## ̃
p) +
p
## L
f
## 1)
## ]
## .(48)
Note  that  the  right  hand  side  of  (48)  is  the  dual  value  of  a
perturbed version of the problem in (5), where the constraints
are perturbed by
p
## L
f
- Since this perturbed problem also has
null duality gap, we can use the perturbation inequality in [61,
§5.6.2] to further bound (48) as
## D
## ∗
θ
## ≥P
## ∗
## −
## ̃
λ
## ∗T
## (
p
## L
f
## 1)(49)
## =P
## ∗
## −
p
## L
f
## ∥
## ∥
## ∥
## ̃
λ
## ∗
## ∥
## ∥
## ∥
## 1
## .(50)
This completes the proof.
## APPENDIXB
## TRAINING OVER AFAMILY OFCONFIGURATIONS
As   mentioned   in   Remark   3,   in   practice,   we   train   the
RRM policies over afamilyof random network configurations
N∈ N.  Each  configuration,  drawn  from  an  underlying  dis-
tributionD
## N
,  represents  a  random  placement  of  transmitters
and  receivers  and  models  the  long-term  channel  components
stemming from signal attenuation due to the physical distance
between  the  transmitters  and  receivers,  alongside  deviations
due  to  obstacles  in  the  environment.  We  reformulate  the
resilient RRM formulation in (5) as
max
p,γ,x,z
## E
## N
## [
U(x(N))−
α
## 2
‖z(N)‖
## 2
## 2
## ]
## ,(51a)
s.t.x(N)≤E
## H
[f(H,p(H),γ(H))|N],D
## N
## -a.e.  (51b)
x(N)≥f
min
−z(N),D
## N
## -a.e.(51c)
p(H)∈[0,P
max
## ]
m
,γ(H)∈Γ
## R
n,m
,z(N)≥0,(51d)
where   the   ergodic   average   ratexand   the   slack   termz
are  nowconfiguration-dependent.  Moreover,  in  (51c)-(51d),
## D
## N
-a.e.  implies  that  the  constraints  should  be  satisfied  for
almost  all  large-scale  fading  configurationsNdrawn  from
the distributionD
## N
. Introducing non-negative dual multiplier
functionsλ:N →R
n
## +
andμ:N →R
n
## +
, we can derive the
corresponding Lagrangian function as
## L(p,γ,x,z,λ,μ)
## =E
## N
## [
U(x(N))−
α
## 2
‖z(N)‖
## 2
## 2
−λ(N)
## T
[x(N)−E
## H
[f(H,p(H),γ(H))|N]]
−μ(H
## `
## )
## T
## [f
min
−z(N)−x(N)]
## ]
## .(52)
As  for  the  primal-dual  learning  algorithm,  we  now  draw
a  set  ofBnetwork  configurations{N
b
## }
## B
b=1
according  to
the  distributionD
## N
,  and  we  further  drawB×Tfading
samples{H
b,t
## }
## B,T
b=1,t=1
according to the distributionD
## H
## . For
any functionsF:N →RandF
## ′
:H→R, we define
## ˆ
## E
## N
## [F(N)]
## :
## =
## 1
## B
## B
## ∑
b=1
## F(N
b
## ),(53)
## ˆ
## E
## H
## [F
## ′
## (H)|N
b
## ]
## :
## =
## 1
## T
## T
## ∑
t=1
## F
## ′
## (H
b,t
## ).(54)
Then, the primal RRM policy parameters will be updated as
θ
p
k+1
## =θ
p
k
## +η
p
δ
p
k
## ,(55)
θ
γ
k+1
## =θ
γ
k
## +η
γ
δ
γ
k
## ,(56)
whereδ
p
k
, andδ
γ
k
are defined as
δ
p
k
## =
## ˆ
## E
## N
## [
## ∇
θ
p
## {
λ(N)
## T
## ˆ
## E
## H
[f(H,p(H),γ(H))|N]
## }
## ]
## ,
δ
γ
k
## =
## ˆ
## E
## N
## [
## ∇
θ
γ
## {
λ(N)
## T
## ˆ
## E
## H
[f(H,p(H),γ(H))|N]
## }
## ]
## .
As the remaining primal and dual policies are not parameter-
ized,  we  update  the  primal  and  dual  variables  corresponding
to each training configuration separately. In particular, for any
b∈ {1,...,B},  let(x
b
## ,z
b
## ,λ
b
## ,μ
b
)respectively  denote  the
ergodic  average  rate,  slack  and  dual  variables  corresponding
to theb
th
configuration, i.e.,
## (x
b
## ,z
b
## ,λ
b
## ,μ
b
) = (x(N
b
),z(N
b
),λ(N
b
),μ(N
b
## )).
Then, for theb
th
configuration,b∈{1,...,B}, we update the
ergodic average rate and slack variables as
x
b,k+1
## =x
b,k
## +η
x
δ
x
b,k
## ,(57)
z
b,k+1
## =
## [
z
b,k
## +η
z
δ
z
b,k
## ]
## +
## ,(58)
whereδ
x
b,k
andδ
z
b,k
are defined as
δ
x
b,k
## =∇
x
b,k
{U(x
b,k
## )}+μ
b,k
## −λ
b,k
## .
δ
z
b,k
## =μ
b,k
## −αz
b,k
## .
Finally, we update the dual variables as
λ
b,k+1
## =
## [
λ
b,k
## −η
λ
δ
λ
b,k
## ]
## +
## ,(59)
μ
b,k+1
## =
## [
μ
b,k
## −η
μ
δ
μ
b,k
## ]
## +
## ,(60)
whereδ
λ
b,k
andδ
μ
b,k
are defined as
δ
λ
b,k
## =x
b,k
## −
## ˆ
## E
## H
[f(H,p(H),γ(H))|N
b
## ],
δ
μ
b,k
## =f
min
## −z
b,k
## −x
b,k
## .

arXiv:2407.06518v2  [cs.LG]  16 Jun 2025
## 1
Graph Neural Networks and Deep Reinforcement
Learning Based Resource Allocation for V2X
## Communications
Maoxin Ji, Qiong Wu,Senior Member, IEEE, Pingyi Fan,Senior Member, IEEE,
Nan Cheng,Senior Member, IEEE, Wen Chen,Senior Member, IEEE,
Jiangzhou Wang,Fellow, IEEE, Khaled B. Letaief,Fellow, IEEE
Abstract—In the rapidly evolving landscape of Internet of Ve-
hicles  (IoV)  technology,  Cellular  Vehicle-to-Everything  (C-V2X)
communication has attracted much attention due to its superior
performance   in   coverage,   latency,   and   throughput.   Resource
allocation within C-V2X is crucial for ensuring the transmission
of safety information and meeting the stringent requirements for
ultra-low latency and high reliability in Vehicle-to-Vehicle (V2V)
communication.  This  paper  proposes  a  method  that  integrates
Graph Neural Networks (GNN) with Deep Reinforcement Learn-
ing (DRL) to address this challenge. By constructing a dynamic
graph  with  communication  links  as  nodes  and  employing  the
Graph  Sample  and  Aggregation  (GraphSAGE)  model  to  adapt
to  changes  in  graph  structure,  the  model  aims  to  ensure  a
high   success   rate   for   V2V   communication   while   minimizing
interference   on   Vehicle-to-Infrastructure   (V2I)   links,   thereby
ensuring the successful transmission of V2V link information and
maintaining high transmission rates for V2I links. The proposed
method  retains  the  global  feature  learning  capabilities  of  GNN
and supports distributed network deployment, allowing vehicles
to extract low-dimensional features that include structural infor-
mation from the graph network based on local observations and
to  make  independent  resource  allocation  decisions.  Simulation
results  indicate  that  the  introduction  of  GNN,  with  a  modest
increase in computational load, effectively enhances the decision-
making  quality  of  agents,  demonstrating  superiority  to  other
methods.  This  study  not  only  provides  a  theoretically  efficient
resource  allocation  strategy  for  V2V  and  V2I  communications
This work was supported in part by the National Natural Science Founda-
tion  of  China  under  Grant  61701197  and  Grant  62071296;  in  part  by  the
National  Key  Research  and  Development  Program  of  China  under  Grant
2021YFA1000500(4);  in  part  by  the  National  Key  Project  under  Grant
2020YFB1807700; in part by Shanghai Kewei under Grant 22JC1404000; in
part by the Research Grants Council under the Areas of Excellence Scheme
under  Grant  AoE/E-601/22-R;  and  in  part  by  the  111  Project  under  Grant
## B23008.
Maoxin  Ji  and  Qiong  Wu  are  with  the  School  of  Internet  of  Things
Engineering,   Jiangnan   University,   Wuxi   214122,   China   (e-mail:   maox-
inji@stu.jiangnan.edu.cn, qiongwu@jiangnan.edu.cn).
Pingyi  Fan  is  with  the  Department  of  Electronic  Engineering,  Beijing
National Research Center for Information Science and Technology, Tsinghua
University, Beijing 100084, China (e-mail: fpy@tsinghua.edu.cn).
Nan  Cheng  is  with  the  State  Key  Lab.  of  ISN  and  School  of  Telecom-
munications  Engineering,  Xidian  University,  Xi’an  710071,  China  (e-mail:
dr.nan.cheng@ieee.org).
Wen Chen is with the Department of Electronic Engineering, Shanghai Jiao
Tong University, Shanghai 200240, China (e-mail: wenchen@sjtu.edu.cn).
Jiangzhou  Wang  is  with  the  School  of  Engineering,  University  of  Kent,
CT2 7NT Canterbury, U.K. (email: j.z.wang@kent.ac.uk).
K. B. Letaief is with the Department of Electrical and Computer Engineer-
ing, the Hong Kong University of Science and Technology (HKUST), Hong
Kong (email: eekhaled@ust.hk).
Copyright  (c)  2024  IEEE.  Personal  use  of  this  material  is  permitted.
However,  permission  to  use  this  material  for  any  other  purposes  must  be
obtained from the IEEE by sending a request to pubs-permissions@ieee.org.
but also paves a new technical path for resource management in
practical  IoV  environments.
Index  Terms—V2X,  Resource  Allocation,  Graph  Neural  Net-
work,  Reinforcement  Learning
## I.  INTRODUCTION
## I
N  the  development  of  smart  cities,  Vehicle-to-Everything
(V2X) technology plays an essential role within intelligent
transportation  systems  [1]–[3].  V2X  is  designed  to  enable
comprehensive communication between vehicles and their sur-
rounding  environments,  including  other  vehicles,  transporta-
tion  infrastructure,  pedestrians,  and  network  resources  [4]–
[6].  As  the  automotive  industry  transitions  toward  cutting-
edge  technologies  such  as  autonomous  driving,  intelligent
navigation,  and  automated  parking  [7]–[11],  the  importance
of V2X is increasingly underscored. However, V2X still faces
challenges in terms of performance and safety.
Given these challenges, various V2X technologies have been
developed  to  address  different  aspects  of  vehicular  commu-
nication  [12],  [13].  Among  the  various  V2X  technologies,
Cellular  Vehicle-to-Everything  (C-V2X)  is  considered  to  of-
fer  higher  data  rates,  lower  latency,  and  higher  reliability
than  IEEE  802.11p  technology.  Recently,  the  3rd  Generation
Partnership  Project  (3GPP)  has  standardized  the  New  Radio
Vehicle-to-Everything (NR-V2X) technology in its Release 16
standards [14], [15].
However, with the deployment of these advanced technolo-
gies,  new  issues  arise  [16]–[20].  In  practical  deployments,
the  resource  allocation  problem  becomes  a  crucial  aspect
of  vehicular  network  technology  to  support  the  substantial
wireless communication demands brought by V2X communi-
cation [21]–[27]. This problem is typically NP-hard, making it
challenging to simultaneously meet the reliability requirements
of  vehicle-to-vehicle  (V2V)  links  and  the  rate  requirements
of  vehicle-to-infrastructure  (V2I)  links  in  vehicular  network
environments [28], [29]. Additionally, traditional resource al-
location methods often rely on accurate channel state informa-
tion (CSI) [30], which is quite difficult in environments where
vehicles move at high speeds.
To  tackle  these  resource  allocation  challenges,  researchers
have  turned  to  advanced  algorithms.  With  the  advancement
of   deep   learning   (DL)   and   reinforcement   learning   (RL),
researchers  have  begun  to  leverage  the  powerful  function

## 2
approximation  characteristics  of  deep  reinforcement  learning
(DRL)  to  address  the  resource  allocation  problem  [31]–[36].
In  the  presence  of  inaccurate  CSI,  DRL  can  accumulate  ex-
perience through continuous trial and error, learning a general
strategy  that  can  achieve  better  performance  in  distributed
resource allocation scenarios.
Nonetheless,  it  has  been  observed  that,  under  normal  cir-
cumstances, centralized resource allocation schemes typically
outperform  their  distributed  counterparts  in  terms  of  effec-
tiveness  [37].  This  superiority  is  attributed  to  the  centralized
approach’s access to global information on resource occupancy
and  the  specific  demands  of  each  link,  which  facilitates  the
formulation of superior allocation strategies.
In a distributed setting, however, the agents within reinforce-
ment learning are limited to making decisions based on their
local  observations,  which  often  lack  sufficient  total  system
information.  This  limitation  hinders  effective  collaboration
among  vehicles,  significantly  compromising  the  quality  of
global  resource  scheduling.  The  scenario  is  further  compli-
cated by the high likelihood of resource collisions and conges-
tion, as well as the difficulty in managing mutual interference
between  communication  links.  Additionally,  in  environments
where  vehicles  are  in  high-speed  motion,  the  CSI  derived
from  local  vehicle  observations  is  laden  with  considerable
noise  [38],  making  it  challenging  to  accurately  characterize
the channel conditions. This, in turn, can adversely affect the
performance of DRL.
To address these challenges, researchers have explored the
potential  of  Graph  Neural  Networks  (GNNs).  GNNs  possess
unique  advantages  in  extracting  global  information  and  miti-
gating noise, which is reflected in their superior performance
across  a  variety  of  tasks  such  as  link  prediction  [39],  node
classification [40], graph classification [41], and graph genera-
tion. The mechanism of GNNs involves iteratively aggregating
features  from  neighboring  nodes,  allowing  information  to
propagate layer by layer along the edges. Consequently, multi-
layer GNNs are capable of capturing node features that encap-
sulate  global  information  while  also  effectively  suppressing
noise  during  the  aggregation  process.  This  hierarchical  and
iterative  approach  to  information  processing  enables  GNNs
to  discern  complex  patterns  and  dependencies  within  graph-
structured data, thereby enhancing their utility in a wide range
of applications.
In fact, in the literature, many works have already attempted
to  integrate  GNNs  with  DRL  to  address  complex  issues.
However, due to the unique structure of GNNs, most methods
that combine GNNs operate as a centralized framework. More-
over, traditional GNNs struggle to handle dynamic changes in
graph structures; once the number of nodes or the connections
between  nodes  change,  various  adjustments  to  the  graph  are
required, and in some cases, the network needs to be retrained.
This  is  particularly  problematic  in  vehicular  networks  where
vehicles are in high-speed motion and the number of vehicles
frequently fluctuates, as it can be detrimental to the network’s
adaptability and efficiency.
The  Graph  Sample  and  Aggregate  (GraphSAGE)  model,
introduced by William Hamilton, Rex Ying, and Jure Leskovec
in  2017  [42],  is  a  variant  of  GNNs  tailored  for  dynamic
graph  structures.  It  can  learn  a  general  aggregation  function
applicable  to  all  nodes  to  handle  the  issue  of  changing  node
quantities, while also avoiding high computational costs from
a large number of neighbors by sampling nodes at each layer.
However, GraphSAGE primarily focuses on aggregating node
features  and  overlooks  the  significance  of  edge  weights.  In
the  context  of  vehicular  networks,  where  V2V  links  are  rep-
resented  as  nodes  and  the  mutual  interference  between  these
links is depicted as edges, the weight of edges can intuitively
represent  the  strength  of  the  interference,  thus  becoming  a
critical parameter.
Moreover, the vehicular network environment is commonly
represented as a complete graph, where nodes(V2V Links) are
interconnected  through  the  relationships  of  interference.  As
the number of vehicles in the environment grows, the graph’s
complexity  escalates,  leading  to  a  substantial  increase  in  the
demand for computational resources. This high resource con-
sumption  is  not  feasible  in  a  vehicular  network  environment
where low latency is a critical requirement.
In this paper, to achieve a more efficient distributed resource
allocation and address the influence of limited and inaccurate
local  observation  states  in  vehicles,  we  propose  a  GNN-
assisted  distributed  deep  reinforcement  learning  (DRL)  algo-
rithm
## 1
. The main contributions of this paper are summarized
as follows:
1)  To  enrich  the  state  information  available  for  vehicles  to
autonomously select resources, we introduce the Graph-
SAGE  framework,  which  is  capable  of  adapting  to  dy-
namic  graph  structures,  and  we  take  into  account  the
characteristics of edges.
2)  To  construct  the  GraphSAGE  framework,  and  find  a
way  to  do  the  resource  allocation,  we  integrate  GNN
with  Double  Deep  Q-Network  (DDQN)  in  a  distributed
scenario, where each V2V link is represented as a node
in the graph and as an agent in the DDQN. In addition,
the  computational  complexity  and  the  robustness  to  the
increasing  of  vehicles.  We  then  test  this  approach  by
simulation.
The  remainder  of  this  paper  is  organized  as  follows:  Sec-
tion  II  reviews  the  related  work.  Section  III  introduces  the
system model. Section IV presents the proposed GNN model,
providing  a  novel  graph  construction  method.  In  Section  V,
we  utilize  the  previously  constructed  GNN  model  to  extract
low-dimensional features containing global information based
on  local  observations  of  vehicles  and  collaborate  with  the
DDQN model to solve the joint resource allocation problem.
Section VI presents the simulation results. Finally, Section VII
concludes the paper.To better understand the proposed method,
we  will  next  review  the  latest  developments  in  the  relevant
directions.
## II.  RELATEDWORK
In  this  section,  we  first  review  some  related  work  based
on  traditional  methods,  and  then  we  review  the  latest  work
## 1
The source code has been released at: https://github.com/qiongwu86/GNN-
and-DRL-Based-Resource-Allocation-for-V2X-Communications

## 3
that utilizes DRL and GNN to address the resource allocation
problem.
## A.  Traditional Methods
Traditional resource allocation methods often employ game
theory,  auction  theory,  and  evolutionary  algorithms  for  their
studies.  In  [43],  a  wireless  channel  resource  management
method  based  on  Device-to-Device  (D2D)  communication
was  investigated.  The  requirements  for  delay  and  reliability
in  V2V  communication  were  transformed  into  optimization
constraints. These constraints can be directly computed using
slowly varying channel information. The channel resource al-
location problem was formulated as an optimization problem.
A heuristic algorithm was employed to solve it. In [44], vehicle
service  access  categories  were  divided  into  safety  and  non-
safety  Vehicle  User  Equipment.  Its  target  was  to  maximize
the  system’s  total  throughput.  In  [45],  coexistence  issues
between  C-V2X  users  and  vehicle  ad  hoc  network  users  in
unlicensed spectrum were studied. A spectrum sharing scheme
based  on  energy  sensing  was  proposed,  in  order  to  reduce
conflicts  between  the  two  types  of  users,  where  matching
theory  was  used  to  study  the  wireless  resource  allocation
problem,  and  the  dynamic  resource  allocation  algorithm  for
vehicles  was  presented.  In  [46],  the  exact  expression  for  the
ergodic  capacity  of  a  single  VUE  was  derived,  considering
imperfect  CSI.  A  Simulated  Annealing  (SA)  algorithm  was
used to obtain a good power allocation result. In [47], a low-
latency  V2V  communication  resource  allocation  scheme  was
proposed based on 802.11p and C-V2X technologies. Cellular
base  stations  were  used  to  determine  channel  selection  in
a  hybrid  architecture.  The  delay  minimization  problem  was
formulated as a maximum weighted independent set problem.
A greedy V2V link selection algorithm was proposed, with a
derived theoretical performance lower bound.
In  [48],  a  multi-state  cooperation  methodology  was  pro-
posed. Energy was allocated among nodes state-by-state using
geometric and network decomposition methods. The duration
of  each  state  was  optimized  to  maximize  the  utility  of  the
nodes.  In  [49],  a  cross-layer  adaptive  resource  allocation
algorithm  for  packet-based  Orthogonal  Frequency  Division
Multiplexing (OFDM) systems was presented. This algorithm
considered  random  traffic  arrivals  and  user  fairness  issues.  It
enhanced  system  spectral  efficiency  and  improved  queuing
performance.   In   [50],   a   wireless   powered   communication
network  with  cooperative  groups  was  investigated.  A  semi-
definite  relaxation  method  was  employed  to  jointly  optimize
time allocation, beamforming vectors, and power distribution.
This  was  done  under  the  constraints  of  available  power  and
quality of service requirements for two communication groups.
The global optimal solution for each problem was guaranteed.
In  [51],  a  scenario  in  sensor  networks  was  studied  where
a  mobile  control  center  powered  the  sensors  via  RF  signals
and collected their information. Two solutions were provided,
which enhanced energy efficiency. In [52], the multicast rout-
ing problem based on network coding was explored. The aim
was  to  achieve  the  maximum  flow  multicast  routes  in  ad
hoc networks. Statistical characteristics of encoding nodes and
maximum  flow  in  ad  hoc  networks  were  analyzed  based  on
random graph theory. In [53], node mobility was considered.
A method capable of tracking dynamic topology changes was
proposed.  This  method  allowed  for  intersecting  paths  and
significantly  improved  end-to-end  delay  and  packet  delivery
ratio performance.
B.  Methods Based on DRL and GNN
Recently,  DRL  and  GNN  have  increasingly  been  applied
to  solve  resource  allocation  problems.  In  [54],  reinforcement
learning was first introduced to the resource allocation domain,
proposing a distributed decision-making scheme. In [55], DRL
was  used  to  study  resource  allocation  in  an  uplink  Non-
Orthogonal  Multiple  Access  (NOMA)  system,  designing  a
discretized multi-Deep Q-learning (DQN) structure to reduce
the  output  dimension,  while  introducing  Deep  Deterministic
Policy  Gradient  (DDPG)  for  decision-making  in  continuous
power allocation. In [56], considering user privacy protection,
Federated  Learning  (FL)  was  introduced  into  resource  allo-
cation.  On  a  large  time  scale,  vehicles  with  similar  channel
conditions are grouped using spectral clustering, and vehicles
within  each  group  train  models  through  FL.  On  a  smaller
time  scale,  vehicles  upload  their  models  to  a  central  entity,
which  aggregates  the  models  and  distributes  them  back  to
each vehicle. In [57], DQN and DDPG methods were applied
within  an  Actor-Critic  framework,  using  DQN  for  discrete
channel selection and DDPG for continuous power selection.
Finally,  Meta  Reinforcement  Learning  was  used  to  learn  a
good initialization method for the network, enhancing its rapid
adaptability  in  dynamically  changing  environments.  In  [58],
graph  embedding  methods  were  used  for  D2D  network  link
scheduling, using graph representation learning to extract node
features  for  power  selection,  and  analyzing  the  impact  of
supervised and unsupervised training on network performance.
In [59], D2D communication links were treated as nodes in a
graph,  with  interference  between  links  represented  as  edges,
modeling  the  wireless  network  as  a  directed  graph  for  joint
channel  and  power  allocation,  achieving  near-optimal  results
with  only  a  few  samples,  and  requiring  execution  times  of
just  a  few  milliseconds.  In  [60],  a  heterogeneous  graph  was
constructed,  and  a  heterogeneous  GNN  was  used  to  learn
policies,  providing  prior  knowledge  for  Deep  Neural  Net-
work(DNN)  to  make  channel  and  power  selections,  reducing
training complexity when the environment changes and DNN
needs  to  be  retrained.  A  parameter  sharing  strategy  was  also
proposed to ensure that the prior knowledge learned by GNN
is beneficial for DNN decision-making.
In summary, while much of the existing work has focused
on  refining  network  architectures  to  achieve  more  efficient
resource allocation strategies, there has been a notable absence
of  consideration  for  enriching  the  information  derived  from
local  observations  of  vehicles.  This  gap  in  the  literature  has
prompted us to embark on this research endeavor.
## III.  SYSTEMMODEL
In  this  section,  we  will  sequentially  introduce  the  basic
structure of the system, the computation method for interfer-

## 4
Fig. 1: System model.
ence, and the resource selection to elucidate the system model
presented in this paper.
## A.  Basic Structure
This  paper  primarily  focuses  on  V2I  and  V2V  communi-
cations  within  the  V2X  paradigm.  As  shown  in  Fig.  1,  we
consider a vehicular traffic model at an intersection, where the
Base Station (BS) is strategically located at the center of the
intersection. Vehicles enter the roads in a random distribution,
with  a  predefined  range  of  speeds;  each  vehicle  randomly
selects  a  speed  and  maintains  a  constant  velocity.  In  this
environment, vehicles communicate with the BS via V2I links
to  transmit  high-rate  entertainment  and  lifestyle  information.
Additionally, vehicles utilize V2V links to communicate with
each   other,   transmitting   critical   safety   information   during
driving, which requires high reliability.
## B.  Interference Calculation Method
Assume there aremcellular users (CUEs) communicating
with  the  base  station,  denoted  asM= [1,2,3,...,m],  andk
pairs  of  V2V  users  (VUEs),  denoted  asK= [1,2,3,...,k].
Considering  the  relatively  sparse  utilization  of  uplink  re-
sources,  to  further  optimize  spectral  efficiency,  we  assume
that  V2V  and  V2I  links  share  orthogonally  allocated  up-
link spectrum [61]. Therefore, the Signal-to-Interference-plus-
Noise Ratio (SINR) of thei-th CUE can be expressed as:
γ
c
## [i] =
## P
c
i
h
i
σ
## 2
## +
## P
j∈K
ρ
j
[i]P
v
j
## ̃
h
j
## (1)
where
## P
j∈K
ρ
j
[i]P
v
j
## ̃
h
j
represents the interference caused to
thei-th CUE by VUEs using the same channel. In this context,
ρ
j
[i] = 1indicates  that  thej-th  VUE  and  thei-th  CUE  are
utilizing  the  same  channel,  whereasρ
j
[i] = 0otherwise.P
v
j
denotes the transmit power of thej-th VUE, and
## ̃
h
j
signifies
the  power  gain  of  thej-th  VUE.  The  termσ
## 2
represents  the
noise power, whileP
c
i
indicates the transmit power of thei-th
CUE, andh
i
denotes the channel gain. According to Shannon’s
formula, the communication capacity of thei-th CUE can be
expressed as:
## C
c
[i] =B·log(1 +γ
c
## [i])(2)
whereBrepresents the channel bandwidth.
Similarly, the SINR for thej-th VUE can be expressed as:
γ
v
## [j] =
## P
v
j
## ·g
j
σ
## 2
## +G
## V2I
## +G
## V2V
## (3)
where:
## G
## V2I
## =
## X
i∈M
ρ
j
[i]P
c
i
g
i,j
## (4)
represents  the  interference  from  V2I  links  within  the  same
resource block and
## G
## V2V
## =
## X
i∈M
## X
j
## ′
∈K,j̸=j
## ′
ρ
j
## [i]ρ
j
## ′
[i]P
v
j
## ′
g
v
j
## ′
## ,j
## (5)
represents  the  interference  from  other  V2V  links  within  the
same resource block, whereg
j
represents the power gain of the
j-th VUE, whileg
i,j
andg
v
j
## ′
## ,j
denote the interference power
gains from thei-th CUE and thej
## ′
-th VUE, respectively. The
channel capacity of thej-th VUE can be expressed as follows:
## C
v
[j] =B·log(1 +γ
v
## [j])(6)
## C.  Resource Selection Method
In  this  paper,  we  refine  the  resource  selection  for  vehicles
into channel selection and power level selection.
•For  a  communication  network  in  the  IoV,  the  efficient
utilization of channel resources is a prerequisite for max-
imizing efficiency. It is crucial to avoid scenarios where
some  channels  are  congested  while  others  remain  idle.
Especially in the context of vehicles autonomously select-
ing channel resources, vehicles need to consider not only
the  success  of  their  own  information  transmission  but
also  whether  they  are  occupying  the  only  viable  option
for  other  vehicles  in  challenging  situations.  Therefore,
It  cannot  achieve  global  optimization  just  by  choosing
the optimal resources for each vehicle based on its own
collected data, the overall benefit is the critical issue.
•The  choice  of  power  level  often  occurs  after  channel
resource  selection.  Smaller  transmission  power  can  re-
duce  interference  with  other  links,  but  it  may  lead  to
transmission  failure  due  to  its  lower  signal  to  noise
and interference ratio over the selected link. Conversely,
selecting higher transmission power causes greater inter-
ference to other links and increases energy consumption.
Hence, choosing an appropriate transmission power level
is crucial for the overall system performance.
Given   that   the   resources   of   V2I   links   can   usually   be
directly allocated by the base station, we consider employing
a  distributed  algorithm  for  the  V2X  resource  allocation  task

## 5
Fig. 2: Vehicle network graph construction.
under the condition of predetermined V2I resource allocation.
Assume the number of subchannels equals the number of V2I
links,  denoted  asm,  and  the  number  of  power  levels  in  the
power  list  for  V2V  communication  isn.  Each  V2V  link  has
a total ofm·nresource selection options. The objective is to
minimize  the  interference  to  V2I  links  while  satisfying  the
latency  requirements  and  reliability  of  V2V  links,  thereby
maximizing  the  transmission  rate  of  V2I  links.  To  better
evaluate  the  performance  of  V2V  links,  we  transform  the
reliability requirements of V2V links into outage probabilities
## [43].
The interaction process between the model and the environ-
ment can be described as follows:
At a larger time scale, vehicles determine neighbor informa-
tion based on distance relationships, implicitly constructing a
graph. At a smaller time scale, vehicles acquire local observa-
tions  of  the  environment  and  collect  information  transmitted
by  neighbors.  They  aggregate  these  inputs  through  a  model
to  obtain  low-dimensional  features  that  encapsulate  global
information. Subsequently, policies learned through Deep Re-
inforcement  Learning  (DRL)  are  used  to  select  channels  and
transmit powers. It is important to note that while vehicles are
participants in the system model, in the algorithm, V2V links
serve as nodes in the graph and agents in the DRL framework.
The final actions derived from algorithmic decisions are exe-
cuted by the vehicles themselves. This decentralized approach
leverages local interactions and learned strategies to optimize
resource allocation in vehicular networks.
## IV.  DESIGN OFGRAPHNEURALNETWORKMODELS
## A.  Graph Construction
To  construct  a  graph  representation  of  the  vehicular  net-
work,  we  treat  each  V2V  pair  as  a  node,  denoted  asN
g
## =
## [v
## 1
## ,v
## 2
## ,v
## 3
## ,...,v
k
],  and  the  interference  relationships  between
links as edges. For nodev, it contains an initial feature vector
x
v
and  a  listN(v)storing  the  indices  of  its  neighboring
nodes.  The  initial  feature  of  a  node  encapsulates  the  local
observations  of  channels  and  interference  information  by  the
vehicle. Based on the assumption that the number of subchan-
nels equals the number of CUEs, denoted asm, we record for
thei-th subchannel the instantaneous channel power gain for
V2V links, represented asG
t
[i],i∈M, the subchannel power
gain from the transmitter to the receiver in V2I links, denoted
asH
t
[i],i∈M, and the interference signal strength from the
previous  time  slot,  denoted  asI
t−1
[i],i∈M.  Consequently,
the feature of nodevcan be expressed as
x
v
## ={G
t
## ||H
t
## ||I
t−1
## }(7)
where||denotes the concatenation of vectors.
Existing methods predominantly construct the vehicular net-
work as a complete graph, emulating the mutual interference
relationships  among  all  links.  However,  when  the  number  of
vehicles in the environment is substantial, the graph becomes
exceedingly  complex,  and  the  computational  load  for  aggre-
gating node features escalates, leading to prolonged decision-
making times and potentially introducing additional delays. To
address this issue, we propose constructing the graph based on
the communication relationships between vehicles. Since each
V2V  pair  consists  of  a  transmitting  vehicle  and  a  receiving
vehicle, and assuming there are s vehicles in the environment,
represented  asv= [V
## 1
## ,V
## 2
## ,V
## 3
## ,...,V
s
].  We  assign  a  unique
label to each V2V link, denoted asV
t
toV
r
, whereV
t
## ,V
r
## ∈V.
Here,V
t
denotes  the  transmitting  vehicle,  andV
r
denotes
the  receiving  vehicle.  Fig.  2  illustrates  our  proposed  graph
construction  method  based  on  communication  relationships.
Assume  that  vehicleV
x
has  three  destination  vehicles:V
m
## ,
## V
p
, andV
o
. At the same time,V
x
is also the target vehicle for
vehiclesV
y
andV
z
. The labels for the V2V link nodes formed
by  these  vehicles  are  as  follows:V
x
toV
m
## ,V
x
toV
p
## ,V
x
to
## V
o
## ,V
y
toV
x
,  andV
z
toV
x
.  For  each  node,  taking  the  node
## V
x
toV
m
as  an  example,  we  consider  all  nodes  with  labels
containing  eitherV
x
orV
m
as  neighbors  of  the  nodeV
x
to
## V
m
. This includes all nodes labeled asV
x
toZ,ZtoV
x
## ,V
m
toZ, andZtoV
m
, whereZrepresents any vehicle that meets
the conditions.
We  stipulate  that  each  vehicle  selects  three  transmission
destinations from a list of nearby neighboring vehicles, mean-
ing  that  each  vehicle  initiates  three  V2V  links.  As  a  result,
the  total  number  of  V2V  links  in  the  environment  is3s,
where  s  is  the  number  of  vehicles.  For  each  vehicle,  the
number of its neighboring vehicles can be approximated to be
around 12. This approximation is based on the fact that each
vehicle(V
x
## ,V
m
)has  three  outgoing  links(V
x
toZ,V
m
toZ)
and an uncertain number of incoming links(ZtoV
x
,ZtoV
m
## ).
However,  since  the  total  number  of  links  is  three  times  the
number  of  vehicles,  the  average  number  of  times  a  vehicle
serves  as  a  receiver  is  also  3.  Therefore,  the  number  of
neighbors  for  each  vehicle  is  approximately  12  and  remains
constant regardless of the increase in the number of vehicles in
the environment. In contrast, in a complete graph, the number
of  neighbors  for  each  node  is3s−1,  which  continuously
increases  with  the  number  of  vehicles,  leading  to  a  higher
complexity as the number of vehicles grows.
In  conclusion,  the  graph  construction  method  based  on
communication  relationships  that  we  propose  can  limit  the
number of neighbors for each node to a relatively stable count.
Although it overlooks some interference relationships between
links,  it  essentially  preserves  the  strongest  interference  from
neighbors.  When  the  vehicle  density  is  high,  features  in  the
graph  can  still  be  extracted  with  a  relatively  small  compu-
tational  load.  Moreover,  due  to  the  characteristic  of  feature

## 6
propagation  layer-by-layer  in  the  graph,  even  if  there  is  no
direct connection between nodes, they can still be influenced
by  distant  nodes  after  multiple  iterations.  Furthermore,  the
rationale  behind  choosing  to  construct  the  graph  based  on
communication  relationships  rather  than  physical  distances
lies  in  two  aspects:  on  one  hand,  this  approach  intuitively
reflects  the  communication  relationships  between  links,  and
the edges between nodes reflect the interference between links.
On  the  other  hand,  this  method  reduces  the  communication
requirements  for  vehicles  when  collecting  data  needed  for
decision-making, thereby facilitating the implicit construction
of  the  graph  among  vehicles.  If  the  graph  is  constructed
based on the physical distances, the topology of the graph is
varying too fast as the vehicles moving, which may cause high
complexity  for  accurately  keeping  the  graph  structure,  while
the variation of physical distance bias in the graph also leads to
more bias on the interference estimation of different links. For
the six neighbor nodes represented byV
x
→ZandV
m
## →Z,
vehiclesV
x
andV
m
possess  all  relevant  information.  As  for
the  neighbor  nodes  represented  byZ→V
x
andZ→V
m
## ,
they  can  carry  node  features  and  other  pertinent  information
when  transmitting  toV
x
andV
m
.  Thus,  by  establishing  a
bidirectional connection betweenV
x
andV
m
, information can
be  transmitted  within  the  graph  without  incurring  additional
communication overhead.
We have performed a comparative analysis of the computa-
tional  load  in  graph  networks  under  both  complete  and  non-
complete graph scenarios. Withsvehicles in the environment,
the  graph  contains3snodes.  Assuming  each  node  has  a
feature dimension ofD
input
= 60and an output dimension of
## D
output
= 20,  considering  a  single-layer  aggregation  model.
The  number  of  neighbors  for  each  node  isN
nei
,  thus,  the
required multiplication operations can be calculated as follows:
## N=D
input
## ·D
output
·3s·N
nei
## (8)
When  constructing  a  complete  graph,N
nei
## = 3s−1,
whereas   for   the   graph   construction   method   we   propose,
## N
nei
= 12. Essentially, the difference in the number of mul-
tiplication  operations  between  these  two  graph  construction
methods  is  determined  by  the  number  of  neighbors,  and  the
ratio  of  their  computational  loads  is  also  the  ratio  of  the
number of neighbors. Therefore, the property of our proposed
method, where the number of neighbors does not increase with
the number of vehicles, becomes particularly significant.
To  better  characterize  the  vehicular  network  environment,
we  assign  a  weight  to  each  edge  in  the  graph.  Generally,
the  interference  caused  by  links  that  are  farther  away  is
smaller  to  the  current  link.  Therefore,  we  record  the  dis-
tances  between  transmitters,  represented  as  a  square  matrix
## D=  [d
## 11
## ,d
## 12
## ,...,d
## 1s
## ;d
## 21
## ,d
## 22
## ,...,d
## 2s
## ;...;d
s1
## ,d
s2
## ,...,d
ss
## ].
Suppose the interference between the linksV
m
toV
n
andV
x
toV
y
corresponds  to  the  edge  between  nodesv
p
andv
q
,  the
weight of which can be represented as:
δ
pq
## = 1−
d
mx
max(D)
## (9)
B.  GNN Network
After  constructing  the  graph,  we  will  introduce  the  GNN
model. Due to the frequent changes in the number of vehicles
and   the   communication   relationships   between   vehicles   in
vehicular networks, traditional GNN models struggle to adapt
to  the  rapid  changes  in  node  count  and  adjacency  matrix,
necessitating frequent adjustments to the graph structure such
as  pruning  or  adding  edges,  and  even  requiring  retraining  of
the  model.  Therefore,  we  introduce  the  GraphSAGE  model,
which  is  adept  at  handling  dynamic  and  large-scale  graph
structures, and enhance it by incorporating edge weights into
the node feature aggregation process.
The  operation  of  the  GraphSAGE  model  can  be  divided
into three main steps: neighbor sampling, feature aggregation,
and feature update. Neighbor sampling is applicable to large-
scale  graph  processing,  where  the  number  of  neighbors  to
be  sampled  for  each  node  at  various  layers  is  predefined,
allowing  for  the  random  selection  of  these  neighbors.  This
random  sampling  mechanism  constrains  the  computational
demand for feature aggregation at each node, ensuring that the
model remains computationally feasible even when confronted
with exceedingly intricate graph structures. Although both the
neighbor sampling function and our proposed graph construc-
tion method serve to manage computational resource expendi-
ture,  our  approach  differs  from  random  sampling  across  all
nodes  in  a  complete  graph.  In  our  constructed  graph,  the
neighbors  sampled  at  each  layer  are  confined  to  a  defined
scope,  and  the  interference  they  exert  on  the  current  node
decreases  with  the  increasing  layer  depth.  This  hierarchical
reduction  in  interference  facilitates  the  extraction  of  superior
features,  as  the  influence  of  second-layer  neighbors  on  the
current node is less than that of first-layer neighbors.
Assuming  the  number  of  neighbors  sampled  isS,  for  a
nodev, the set of sampled neighbors is denoted asN
s
(v), and
the aggregated node feature is represented asz
v
. The feature
aggregation process can be expressed as follows:
z
v
## =f
aggregate
## ({x
u
|u∈N
s
## (v)})(10)
where,f
aggregate
denotes  the  aggregation  function  of  the
model.  We  employ  the  mean  aggregation  function,  but  with
a  key  distinction:  we  incorporate  edge  weights  to  reflect  the
importance  of  each  neighboring  node’s  features.  This  can  be
represented as:
z
v
=σ(W
a
## ·
## X
u∈N
s
## (v)
## X
u
## ·δ
uv
## |N
s
## (v)|
## +b
a
## )(11)
where,W
a
signifies  the  weights  of  the  aggregation  function,
b
a
denotes  the  bias  term  of  the  aggregation  function,  andσ
signifies the activation function.
For the feature update process, we combine the aggregated
results of the neighbor features with the initial features of the
node itself to obtain the final node feature embedding:
h
v
## =f
update
## (z
v
## ,x
v
## )(12)
In  this  approach,  we  select  summation  as  the  method  to
integrate the aggregated results of the neighbor features with
the  initial  node  features.  This  integration  is  then  processed

## 7
Algorithm  1:GraphSAGE
1Input:Graph network model, Node features;
2Output:Aggregation result;
3Define:Maximum iteration countmax_iterand
convergence thresholdε;
4Initialize:Initialize model,iter←0,
converged←False;
5Large  Time  Scale:Construct global graph;
6Small  Time  Scale:Update and Aggregate Node
## Features;
7whileiter < max_iterandconverged=Falsedo
8foreach nodevfromN
g
do
9Node  Neighbor  Sampling:
10Randomly select five neighbors of nodevand
store them inN
s
## (v)
11foreach neighboru∈N
s
## (v)do
12Randomly select five neighbors of nodeu
and store them inN
s
## (u)
## 13end
14Feature  Aggregation  and  Update:
15foreach neighboru∈N
s
## (v)do
// Update feature of neighbor
u
## 16h
u
## =f
update
## (x
u
## ,f
aggregate
## (x
n
## ,n∈
## N
s
## (u)))
## 17end
// Update feature of nodev
## 18h
v
## =f
update
## (x
v
## ,f
aggregate
## (h
u
,u∈N
s
## (v)))
## 19end
// Check for convergence
## 20converged←check_convergence()
iter←iter+ 1
## 21end
through  feature  extraction  using  weight  parameters  obtained
from  training.  The  resulting  node  embedding  is  denoted  as
h
v
.  Thus,  the  update  functionf
update
can  be  expressed  as
follows:
f
update
## (z
v
## ,x
v
) =σ(W
u
## ·(z
v
## +x
v
## ) +b
u
## )(13)
where,W
u
andb
u
denote the trained weights and bias vector
in  the  feature  update  function.  Consequently,  the  complete
aggregation process for a single round can be represented as:
h
v
## =f
update
## (x
v
## ,f
aggregate
## ({x
u
|u∈N
s
## (v)}))(14)
Similarly,  the  two-layer  aggregation  process  can  be  ex-
pressed as:
h
v
## =f
update
## (x
v
## ,f
aggregate
## ({f
update
## (x
u
## ,
f
aggregate
## ({x
n
|n∈N
s
(u)}))|u∈N
s
## (v)}))
## (15)
Algorithm  1  summarizes  the  feature  extraction  process  of
the GraphSAGE model.
To  ensure  that  the  features  extracted  by  the  GraphSAGE
model  are  beneficial  for  the  agent’s  decision-making,  we
have designed a unique updating mechanism for it. Since the
GraphSAGE  model  is  deployed  globally,  while  the  DDQN
model only affects a single agent, it is challenging to integrate
the two networks for joint training. Therefore, we opt to train
the GraphSAGE model separately.
The training of GNNs typically falls into supervised learn-
ing,  semi-supervised  learning,  or  unsupervised  learning.  Un-
supervised  learning  can  incur  significant  computational  over-
head  during  the  training  phase,  while  supervised  and  semi-
supervised learning are limited by the cost of obtaining node
labels.  Consequently,  we  aim  to  find  a  cost-effective  method
that provides a learning direction for the network and enhances
the decision-making capabilities of the DDQN model.
In  fact,  we  employ  the  key  role  of  GraphSAGE  model
to  aggregate  node  features,  aiding  the  agent  in  discerning
the  quality  of  each  channel.  The  rewards  obtained  after  the
DDQN  network  taking  actions  provide  a  sound  assessment
of  the  channels.  Consequently,  it  can  store  the  reward  in-
formation  acquired  by  the  agent  for  each  sub-channel  in  a
matrix  corresponding  to  the  number  of  sub-channels,R
g
## =
## [r
## 1
## ,r
## 2
## ,r
## 3
## ,...,r
m
].  This  matrix  serves  as  the  labels  for  the
corresponding nodes.
However, the stored reward values are with a certain latency,
making  them  unsuitable  as  absolute  labels  currently.  Instead,
they  still  provide  a  fuzzy  directional  guide  for  the  network’s
learning in complex environments. To address such a problem
and  trying  to  efficiently  use  the  restored  reward  values,  we
propose  a  more  moderate  update  strategy.  This  strategy  in-
volves using a lagged network to aggregate node features and
weighting  them  with  the  labels  according  to  a  specific  ratio.
This approach has two main benefits:
1)  It weakens the absolute influence of the labels, maintain-
ing the stability of learning.
2)  It gradually guides the network’s predictions towards the
ideal label values.
By  incorporating  this  moderated  update  strategy,  one  can
ensure  a  balance  between  learning  stability  and  directional
guidance, ultimately enhancing the performance of the DDQN
model  in  making  decisions  based  on  the  aggregated  features
from the GraphSAGE model.
Specifically, the Mean Squared Error (MSE) function is used
here as the loss function for the network, defined as follows:
## Loss(θ) =
## X
v∈N
g
## (y
v
## −h
v
## )
## 2
## (16)
where:
y
v
## =κh
old
v
+ (1−κ)R
v
g
## (17)
whereθrepresents  the  weighting  parameters  in  the  Graph-
SAGE model,y
v
denotes the smoothed labels used for network
updates,κindicates  the  weighting  factor  for  the  aggregation
results,R
v
g
represents the label for nodev, andh
old
v
signifies
the aggregation result from the lagged network.
## V.  THEGNN-DDQN MODEL FORRESOURCE
## ALLOCATIONPROBLEMS
In this section, we primarily introduce the method for solv-
ing  the  resource  allocation  problem  in  V2X  communication
based  on  the  GNN-DDQN  model.  First,  we  present  the  key
equations  of  reinforcement  learning  and  the  core  principles

## 8
of  the  DDQN  model.  Then,  we  discuss  how  to  combine  the
DDQN  model  with  the  previously  mentioned  GraphSAGE
model to address the resource allocation problem.
A.  Key Formulas in RL and DDQN
Reinforcement learning are typically formulated as Markov
Decision  Processes  (MDPs),  which  manifest  as  interactions
between an agent and an environment. The agent acquires state
information from the environment, makes decisions according
to a policyπ, and then executes an action. The environment, in
turn, provides the agent with a reward and updates the current
state.
Specifically, at each time stept, the agent obtains the current
states
t
from  the  state  space  of  the  environment  and  selects
an  appropriate  actiona
t
from  the  action  spaceAaccording
to  the  existing  policyπto  choose  the  transmission  channel
and  transmission  power  for  the  V2V  link.  The  policyπis
determined  by  a  state-action  function,  also  known  as  the  Q-
function, denoted asQ(s
t
## ,a
t
). In deep reinforcement learning,
the Q-function is typically approximated using deep learning
to  adapt  to  complex  environmental  changes.  After  the  agent
takes  an  action,  the  environment  will  transit  to  a  new  state
s
t+1
and provides a rewardr
t
that evaluates the quality of the
action based on the results of the agent’s choice. In this paper,
the reward is derived from the outage probability of the V2V
link and the rate of the V2I link.
Next,  we  will  sequentially  introduce  the  details  of  state,
action, and reward in the DDQN network:
1)  State  space:For  the  V2X  environment  we  consider,
the  true  state  information  primarily  consists  of  the  vehicle’s
observations  of  the  environmentx
v
and  the  low-dimensional
featuresh
v
extracted  from  these  observations  by  the  Graph-
SAGE model. To assist the agent in making better decisions,
each  vehicle  sends  its  channel  selection  information  to  its
target vehicles. Based on this, we collect each agent’s neigh-
boring  agents’  previous  channel  selection  informationN
t−1
and  calculate  the  ratioL
t
between  the  remaining  bits  to  be
sent by the vehicle and the total bits that need to be sent, as
well  as  the  remaining  transmission  timeU
t
under  the  delay
constraint.  Combining  these  pieces  of  information,  the  state
acquired by the agent is represented as follows:
## S
t
v
## =
## 
h
t
v
## ||x
t
v
## ||N
v
t−1
## ||L
v
t
## ||U
v
t

## (18)
2)  Action space:Based on the collected and observed state
information,  the  DDQN  network  selects  an  actiona
t
## ∈A
according  to  the  policyπ.  Since  the  agent  needs  to  select
both  the  subchannel  and  the  power  level  simultaneously,  we
combine  these  two  types  of  actions  into  a  composite  action.
The  composite  action  selected  by  the  agent  is  mapped  onto
two  dimensions,  representing  the  choices  of  subchannel  and
power level, respectively. In this paper, we consider a relatively
simple  case  with  three  power  levels  andmresource  blocks.
Therefore, there are a total of3×mpossible actions. Assuming
the agent selects actiona
t
, we decompose it as follows:
a
t
r
## =a
t
## %m(19)
and
a
t
p
## =a
t
## /m(20)
where%denotes  the  modulo  operation,  and/represents
division with rounding down to the nearest integer.a
t
r
denotes
the decomposed subchannel selection action, anda
t
p
represents
the choice of power level.
3)  Reward function:The objective of reinforcement learn-
ing  is  to  enable   V2V  links   in  the  environment  to  meet
the  low  latency  and  high  reliability  requirements  of  V2V
communication  to  the  maximum  extent,  while  minimizing
interference  to  V2I  links  to  maximize  the  transmission  rate
of  V2I  links.  Previously,  we  transformed  the  latency  and
reliability  requirements  of  V2V  links  into  a  requirement  for
outage probability. Therefore, for the design of the reward, we
only need to consider the outage probability of V2V links and
the  transmission  rate  of  V2I  links.  Additionally,  we  have  set
a  penalty  term  based  on  the  time  already  spent  on  the  link
transmission. The reward function is expressed as follows:
r
t
## =λ
c
## X
i∈M
## C
c
## [i] + (1−λ
c
## )
## X
j∈K
## C
v
## [j]
## −λ
p
## (T
## 0
## −U
t
## )
## (21)
where,λ
c
represents  the  weight  of  the  V2I  link,  andλ
p
represents  the  weight  of  the  utilized  transmission  time.U
t
denotes the remaining time, andT
## 0
signifies the transmission
delay  limit.  Therefore,(T
## 0
## −U
t
)indicates  the  time  used  for
transmission. The agent’s long-term discounted return can be
expressed as:
## R
t
## =E
## "
## ∞
## X
n=0
β
n
r
t+n
## #
## (22)
where,β∈[0,1]represents  the  discount  factor  for  the
reward. A largerβindicates that the agent has a longer-term
perspective, while a smallerβmeans the agent is more focused
on immediate rewards.
In  deep  reinforcement  learning,  the  primary  objective  is
to  learn  an  optimal  policyπ
## ∗
that  maximizes  the  long-term
discounted  reward,  as  well  as  to  develop  a  deep  network
model  that  can  predict  the  Q-values  corresponding  to  state-
action  pairs.  For  a  given  state-action  pair(s
t
## ,a
t
),  the  Q-
valueQ(s
t
## ,a
t
)represents the expected cumulative discounted
reward obtained after taking actiona
t
∈Aaccording to policy
π.  Thus,  the  Q-value  can  be  used  to  assess  the  quality  of  an
action in a given state. Once we have an accurate estimation
of  the  Q-values,  actions  can  be  selected  according  to  the
following equation:
a
t
## =argmax
a∈A
## Q(s
t
## ,a)(23)
This  implies  that  we  select  the  action  with  the  maximum
Q-value.  In  the  DDQN,  the  Q-values  corresponding  to  the
optimal  policy,  denoted  asQ
## ∗
,  can  be  obtained  through  the
following update equation:
## Q
new
## (s
t
## ,a
t
## ) =Q
old
## (s
t
## ,a
t
## ) +α[r
t+1
## +
βQ
target
old
## (s
t+1
,arg max
a∈A
## Q
old
## (s
t+1
## ,a))
## −Q
old
## (s
t
## ,a
t
## )
i
## (24)
where,αis  the  learning  rate,  and  the  second  term  on  the
right-hand  side  of  the  equation  is  the  Temporal  Difference

## 9
Node feature   x
v
## V
t
to Z（None V
t
to V
r
## ）
Z to V
t
## V
r
to Z
Z to V
r
## Neighbors    N
s
v
n
k = 1
k = 2
u
v
n
k = 1
k = 2
u
sample
## ()
s
uN   v
## ()
s
nN   u
## Aggregate 1
## Aggregate 2
## ...
## ...
z
v
## ...
## ...
z
v
## Update
x
v
z
v
x
v
z
v
x
v
## ...
## ...
h
v
## ...
## ...
h
v
Edge weight
## V
t
to V
r
Unique ID
## Environment
## ...
## ...
## ...
## ...
## ...
## ...
## ...
## ...
Q-Network
## ...
## ...
## ...
## ...
Q-Network
## ...
## ...
## ...
## ...
## ...
## ...
## ...
## ...
## Target
Q-Network
## ...
## ...
## ...
## ...
## Target
Q-Network
t
vv
## Sh
## State
## Action
greedy−
## Label Storage
## R
g
v1
## R
g
v3
## R
g
vn
## ...
d1, d2, d3, d4, d5, ...,d
m
d1, d2, d3, d4, d5, ...,d
m
d1, d2, d3, d4, d5, ...,d
m
d1, d2, d3, d4, d5, ...,d
m
## ...
## Reward
## R
g
v2
## Label Softening
Get Q-Value
## (   ,   )
t
Q  S   a
Action index
## MSE
## Update
## Network
## Update
## Network
## Update
## Network
## Constructing
graph
Extracting low-dimensional features
## Making
decisions
Fig. 3: GNN-DDQN framework.
(TD)  error  used  to  update  the  Q-value.  The  discount  factor
is denoted byγ.Q
old
represents the Q-value predicted by the
Q-network,  whileQ
target
old
represents  the  Q-value  predicted  by
the target Q-network.
Assuming the weights of the Q-network are denoted byφ,
the output will be the Q-values corresponding to each action
when the input is the observed state of the agent. We optimize
the parametersφof the Q-network using the TD error, which
can be expressed as follows:
## Loss(φ) =
## X
## (s
t
## ,a
t
## )∈D
## (y
## Q
−Q(s
t
## ,a
t
## ,φ))
## 2
## (25)
where,Ddenotes the set of state-action pairs, andy
## Q
repre-
sents the expected target Q-value, which can be given by the
following equation:
y
## Q
## =r
t
+βQ
target
old
## (s
t+1
## ,argmax
a∈A
## Q
old
## (s
t+1
## ,a),φ
## ′
## )(26)
where,φ
## ′
denotes the parameters of the target Q-network.
B.  GNN-DDQN Framework and Training-Testing Process
Fig.  3  provides  a  detailed  illustration  of  the  algorithm’s
structure  and  operational  steps.  The  operation  of  the  GNN-
DDQN  model  can  be  divided  into  three  steps:  constructing
the  graph,  extracting  low-dimensional  features  about  global
information,  and  making  decisions  based  on  the  Q-values
predicted by the Q-network. Note that the training process of
the GraphSAGE model can be referenced from the previously
introduced content. Here, we will focus on the training of the
DDQN model and the testing of the GNN-DDQN model.
In  reinforcement  learning,  all  data  required  by  the  agents
are generated through interactions between the agents and the
environment.  We  use  the  tuple(s
t
## ,a
t
## ,r
t
## ,s
t+1
)as  a  single
training  sample  and  store  it  in  a  replay  buffer,  from  which
samples are periodically drawn to update the DDQN network.
The environment simulator comprises VUEs, CUEs, and their
channel  models.  Vehicles  in  the  environment  are  randomly
placed at the intersection model according to a uniform distri-
bution. Based on the distance relationships between vehicles,
V2V and V2I communication links are established. The agent
selects  the  channel  and  transmission  power  based  on  the
CSI  in  the  environment.  The  environment  then  updates  the
fading  information  and  interference  information  accordingly,
resulting in a new states
t+1
. Concurrently, the agent receives
a  rewardr
t
based  on  the  quality  of  the  action  taken.  During
the  training  phase,  we  adopt  anε-greedy  policy  to  balance
exploration and exploitation. In the testing phase, actions are
selected based on the predicted Q-values, specifically choosing
the action with the highest Q-value.
Upon  initialization,  the  agent,  operating on  a  large  tempo-
ral  scale,  identifies  its  neighbors  based  on  vehicle-to-vehicle
communication  links,  implicitly  constructing  a  graph  where
edge  weights  are  determined  by  proximity.  On  a  smaller
temporal  scale,  the  agent  collects  local  observations  denoted
asS
t
v
and  aggregates  these  with  features  from  neighboring
agents to perform feature updates, yielding a low-dimensional
representationh
v
.  This  representation,  combined  with  the
local observationsS
t
v
, forms the agent’s state. The agent then
predicts  the  action  with  the  highest  Q-value  using  the  Q-
network. Rewards are obtained from the environment. During
training,  the  Q-values  predicted  for  each  action  are  stored
as  baseline  evaluations,  which  are  then  softened  to  yieldy
v
## ,
guiding the updates of the GNN model. The agent’s strategy
is  refined  using  Q-values  predicted  by  the  target  Q-network,
which also updates the Q-network itself. In the testing phase,
the action with the maximum predicted Q-value from the Q-
network is directly executed as the decision.
Algorithm 2 explicitly expresses the training process of the
GNN-DDQN model, while Algorithm 3 illustrates the testing
process of the GNN-DDQN model.
## VI.  SIMULATIONRESULTS ANDANALYSIS
A.  Simulation settings
The simulations in this study were conducted using Python
3.8  and  TensorFlow  2.6,  adopting  settings  similar  to  those
assumed in the literature [54]. We consider a single-cell system
operating at a 2 GHz carrier frequency. The simulations follow
the Manhattan scenario setup as described in 3GPP TR 36.885
[62],  covering  both  Line  of  Sight  (LOS)  and  Non-Line  of
Sight (NLOS) channel conditions. The distribution of vehicles
is modeled as a spatial Poisson process, randomly distributed
across each lane. It assumes that each vehicle established V2V
communication links with its three nearest neighbors, resulting
in the number of V2V links being three times the number of
vehicles.
We utilize a GraphSAGE model with a depth of 2, sampling
5  neighbors  at  each  layer,  and  incorporating  the  node’s  own
features  for  updates.  The  feature  dimension  extracted  by  the
graph  network  set  as  20.  Each  node’s  feature  dimension
input to the graph network is 60, and an average aggregation

## 10
Algorithm  2:Training Process for GNN-DDQN
Input:GraphSAGE model, Q-network model,
Simulation environment
Output:Q-network, GraphSAGE-network
1Define:Maximum iteration countmax_iterand
convergence thresholdε;
2Initialize:Randomly initialize policyπ, initialize
model, start environment simulation and add vehicles,
CUEs, and VUEs,iter←0,converged←False;
3Large  Time  Scale:Construct global graph;
4Small  Time  Scale:Joint GNN-DDQN model selects
actions;
5whileiter < max_iterandconverged=Falsedo
// Execute feature extraction and
aggregation
6Execute  Algorithm  1
// Run the DDQN Network
7For nodev, the agent selects subchannels and
transmission power based on policyπusingh
v
(Eq. 18) and locally observed states
8The environment simulator generates a new state
s
t+1
and rewardr
t
based on the agent’s actions
(Eq. 21)
9Store the selected subchannels and corresponding
rewards inR
g
10Collect and store the tuple(s
t
## ,a
t
## ,r
t
## ,s
t+1
)in the
experience replay buffer
11Sample a mini-batch from the experience replay
buffer
12Train the DDQN network using the mini-batch
(Eq. 24 and Eq. 25)
13Update the GNN network using labels derived
fromR
g
// Update policyπ
14Update policyπ: select the action with the highest
Q-value (Eq. 23)
## 15converged←check_convergence()
iter←iter+ 1
function is adopted. For the DDQN model, the state dimension
input  is  102,  employing  a  three-layer  neural  network  model
with  500,  250,  and  120  neurons  in  each  layer,  respectively.
The  final  output  the  Q-values  for  60-dimensional  actions.  A
Rectified Linear Unit (ReLU) function is used as the nonlinear
activation function between layers. The activation function can
be expressed as follows:
f
## Relu
## (x) =max(0,x)(27)
The learning rate is set to decrease over the training period.
The  initial  learning  rate  for  the  graph  network  is  selected  as
0.01,  and  for  the  DDQN  network,  it  is  selected  as  0.005,
with both having a minimum value of 0.0001. More detailed
parameter settings are provided in Table I.
Algorithm  3:Testing Process for GNN-DDQN
Input:Trained Q-network model, Trained GraphSAGE
model, Simulation environment
Output:Evaluation results
1Define:Maximum iteration countmax_iter;
2Initialize:Load the Q-network model and
GraphSAGE model, start the environment simulation,
and add vehicles, CUEs, and VUEs,iter←0;
3Large  Time  Scale:Construct global graph;
4Small  Time  Scale:Joint GNN-DDQN model selects
actions;
5whileiter < max_iterdo
// Execute feature extraction and
aggregation
6Execute  Algorithm  1
// Run the DDQN Network
7For nodev, the agent selects the action with the
highest Q-value based onh
v
(Eq. 18) and locally
observed states
8The environment simulator updates the
environment based on the agent’s actions (Eq. 21)
9Update the evaluation results, which include the
average V2I capacity and the success rate of V2V
communication
## 10iter←iter+ 1
TABLE I: System Parameters
Parameters of System Model
DescriptionSpecification
Carrier Frequency2 GHz
Height of Vehicle Antenna1.5 meters
Bandwidth of Single Subchannel1.5 MHz
Gain of Vehicle Antenna3 dBi
Height of Base Station Antenna25 meters
Noise Figure of Vehicle Receiver9 dB
Gain of Base Station Antenna8 dBi
Vehicle Speed36 km/h to 54 km/h
Noise Figure of Base Station Receiver5 dB
Distance Threshold for Neighbor Vehicles150 meters
Number of Lanes in Environment4 per direction, total 16 lanes
Maximum Delay for V2V Link100 ms
Transmission Power Levels[23, 10, 5] dBm
Noise Power-114 dBm
## Weight Coefficients [λ
c
## ,λ
p
## ][0.3, 1]
## First Layer Neighbor Sampling Count5
## Second Layer Neighbor Sampling Count5
Depth of GraphSAGE2
Dimension of Node Feature Output20
Note:  Parameters  such  as  "Carrier  Frequency",  "Height  of  Vehicle  An-
tenna",  "Bandwidth  of  Single  Subchannel",  "Gain  of  Vehicle  Antenna",
"Height of Base Station Antenna", and others are adapted from [54].
## B.  Model Training Status
To  analyze  the  training  process  of  the  network,  we  moni-
tored the training progress. Since our GraphSAGE model and
DDQN  network  are  trained  separately,  we  will  analyze  the
training performance of the two networks individually.
1)  Training Loss of the GraphSAGE Model: Fig. 4 illustrates
the  loss  performance  of  the  GraphSAGE  model  over
5000 training iterations, where the GraphSAGE model is

## 11
Fig. 4: Training loss of GraphSAGE.
Fig. 5: Training effect of GNN-DDQN.
updated 120 times every 50 iterations. It can be observed
that the loss converges rapidly. Since the environment is
reset every 2000 iterations, there is a significant fluctua-
tion in loss whenever the environment is reset. However,
as the number of iterations increases, the fluctuation due
to environmental resets diminishes, and the model begins
to adapt to different environments.
2)  Performance  Comparison  of  the  GNN-DDQN  Network
at Different Training Iterations: Fig. 5 depicts the testing
performance of the policy obtained after 10,000 training
iterations  in  the  simulated  environment.  In  practice,  in
order to achieve a convergent policy, we conducted nearly
40,000  training  iterations.  Here,  we  present  the  results
of the first 10,000 training iterations. It can be observed
that  as  the  number  of  training  iterations  increases,  the
evaluation  V2I  communication  rate  and  average  V2V
communication success rate in the model tests gradually
increase,  although  the  rate  of  increase  gradually  slows
down.
Fig. 6: Relationship between average V2I rate and number of
vehicles.
## C.  Static Environment Testing
Three baseline methods are used for comparison. The first
is  the  random  resource  allocation  method,  where  the  agent
randomly  selects  channels  and  power  levels,  serving  as  a
lower bound. The second is the one mentioned in [63], which
groups  vehicles  with  similar  channel  conditions  together  and
iteratively  allocates  sub-channels.  The  third  is  the  one  used
in  [54],  which  employs  a  general  DQN  model  for  resource
allocation, helping us analyze the performance gains brought
by introducing GNN.
We divide the decision-making process of all agents into ten
batches  to  address  the  issue  of  resource  collisions  caused  by
information delay when agents simultaneously select channels.
Once the agents have made their decisions, they keep their ac-
tions fixed until the next round of reallocation. To obtain more
generalizable  policies,  we  periodically  reset  the  environment
during the training phase.
When  obtaining  test  results  and  plotting  graphs,  we  reset
the environment 100 times, taking the average of 200 samples
for  each  environment,  and  then  averaging  the  data  across
the  100  environments.  We  observed  that  the  policies  learned
by  the  agents  exhibit  fluctuations  in  changing  environments,
but  the  fluctuation  range  is  controllable.  Given  that  factors
such as vehicle density can vary significantly across different
environments,  there  is  no  constant  optimal  solution,  which
makes the presence of fluctuations reasonable.
1)  V2I Communication Rate: Fig. 6 illustrates the relation-
ship  between  the  total  V2I  rate  across  all  sub-channels
and the number of vehicles. From the figure, it is evident
that  as  the  number  of  vehicles  increases,  the  number
of  V2V  links  in  the  environment  also  increases.  Conse-
quently, the interference from V2V communication links
to  V2I  links  increases,  resulting  in  a  decrease  in  the
V2I  link  rate.  Although  both  the  DQN  method  and  our
proposed GNN-DDQN method are fundamentally based
on  reinforcement  learning,  the  incorporation  of  GNN
allows the agent to acquire richer and more comprehen-

## 12
Fig.  7:  Relationship  between  average  V2V  success  rate  and
number of vehicles.
sive global state information, thereby leading to superior
performance. Strategies based on traditional methods and
random  strategies  suffer  particularly  severe  interference,
as reinforcement learning methods can learn policies that
maximize  long-term  rewards  and  thus  perform  better  in
high-density communication environments.
2)  V2V Communication Success Rate: Fig. 7 illustrates the
relationship  between  the  transmission  success  rate  of
all  V2V  links  in  the  environment  and  the  number  of
vehicles.  As  previously  mentioned,  the  number  of  V2V
links  in  the  environment  is  three  times  the  number  of
vehicles. It can be observed that as the number of vehicles
increases, the overall communication success rate shows
a declining trend, which is consistent with common sense.
The success rate of V2V communication using a random
strategy declines at the fastest rate. Other methods exhibit
a  slower  rate  of  decline,  indicating  their  capabilities  of
improved  resource  utilization.  Evidently,  our  proposed
GNN-DDQN method outperforms the conventional DQN
network, further demonstrating that GNN can assist DRL
in enhancing the system performance.
## D.  Strategy Analysis
As shown in Fig. 8, to analyze the impact of GNN on the
strategies  learned  by  the  agents,  we  followed  the  method  of
[54], collecting the decisions made by the agents under differ-
ent remaining transmission times and analyzing the statistical
probability  of  each  power  level  being  selected.  Unlike  [54],
we  imposed  a  significant  penalty  on  the  agents  when  V2V
link  transmission  failed.  Consequently,  when  the  remaining
transmission  time  is  only  0.01  seconds,  the  agents  tend  to
choose higher power levels. As illustrated in the figure, when
the transmission time is ample, the agents tend to select lower
power levels to reduce interference with V2I links. However,
when  the  transmission  time  is  tight,  they  tend  to  choose
higher power to ensure the success of V2V link transmission.
Additionally, at the beginning of the transmission, agents also
Fig. 8: Relationship between remaining time and power selec-
tion.
Fig. 9: Comparison of single decision time between complete
and incomplete graphs.
tend  to  select  higher  power,  possibly  because  the  agents  do
not  reselect  channels  in  every  time  slot,  and  initially  setting
a  higher  power  level  is  a  prudent  choice.  This  indicates  that
the strategies learned by the agents captures certain levels of
experience, helping to analyze the usefulness of the strategies.
Fig.  9  illustrates  the  performance  differences  when  con-
structing  the  GNN  using  a  complete  graph  versus  an  incom-
plete  graph.  When  using  a  complete  graph,  the  number  of
nodes  in  the  environment  increases  linearly  with  the  number
of vehicles, leading to a slight increase in the required training
time.  It  can  be  observed  that  the  time  required  for  using
an  incomplete  graph  remains  almost  the  same  as  a  constant,
whereas  the  time  required  for  a  complete  graph  gradually
increases  as  the  number  of  nodes  increases.  To  ensure  the
reliability of the comparison, we omit the data preprocessing
steps for the incomplete graph scenario here, as the incomplete
graph  requires  an  additional  step  to  obtain  neighbors  from
the  graph.  We  did  not  employ  advanced,  efficient  APIs  opti-

## 13
Fig.  10: Temporal  dynamics  of vehicle  count,  V2I rates,  and
V2V success rates in dynamic environments.
Fig. 11: Algorithm performance box plot: vehicle count, V2I
rates, and V2V success across five time segments.
mized for GNN to accelerate this process [64], [65]; instead,
we  implemented  it  using  the  original  code.  Consequently,
processing  on  the  CPU  may  consume  some  time,  including
delays  caused  by  transferring  data  from  CPU  to  GPU.  Our
comparison  focuses  on  the  computation  speed  on  the  GPU.
For the incomplete graph curve, since the number of neighbors
is small and does not increase with the number of vehicles, the
time required for a single decision remains relatively small and
is less affected by the number of vehicles in the environment.
## E.  Dynamic Environment Testing
Finally, to validate the performance of our proposed method
in environments with dynamically changing vehicle numbers,
we provide the test results under dynamic conditions. On one
hand, the dynamic environment requires high robustness from
the  algorithm  as  the  vehicle  distribution  frequently  changes
over  time.  On  the  other  hand,  the  rapidly  changing  channel
occupancy in the environment demands higher and robust per-
formance from the algorithm. To obtain a rich set of test data,
we designed a dynamic environment using a dictionary to store
the vehicles, deleting the corresponding vehicle entry when a
vehicle leaves the environment. Each time vehicle positions are
updated, there is a certain probability of adding new vehicles;
if  no  vehicles  are  added,  the  probability  increases.  Once  a
vehicle is added, the probability is reset to zero. To ensure a
thorough exploration of a greater number of vehicles, we adopt
a  probability  mode  for  vehicle  addition,  ensuring  a  steady
increase in the number of vehicles within the environment.
In  the  decision-making  process  within  the  dynamic  envi-
ronment,  one-tenth  of  the  vehicles  in  the  environment  make
decisions in each time slot. That is, vehicles are divided into
ten  batches  to  make  decisions  sequentially,  completing  one
batch  every  0.005  seconds,  consistent  with  the  method  we
previously proposed.
1)  The number of vehicles, instantaneous V2I rate, and in-
stantaneous V2V success rate in a dynamic environment:
Fig.  10  shows  the  variation  over  time  of  the  number  of
vehicles,  the  instantaneous  average  success  rate  of  V2V
communication,  and  the  sum  of  the  instantaneous  V2I
communication rates across all channels. The number of
vehicles increases continuously over time. At the begin-
ning of the environment, there is a significant oscillation
in the V2V communication success rate. This oscillation,
which does not occur consistently in every test, is due to
the randomness of the environment and quickly stabilizes.
As can be seen from the figure, the V2V communication
success  rate  remains  very  stable  and  does  not  fluctuate
with  changes  in  vehicle  positions,  but  it  gradually  de-
creases  as  the  number  of  vehicles  in  the  environment
increases.  For  the  V2I  rate,  since  the  strategy  is  trained
in  a  static  environment,  it  cannot  fully  adapt  to  the
changing  environment.  While  ensuring  the  success  rate
of V2V communication, it does not effectively minimize
interference with the V2I links, resulting in considerable
fluctuations in the V2I rate. Overall, the V2I rate shows
a  downward  trend  with  the  increase  in  the  number  of
vehicles.
2)  Results  Analysis:  In  Fig.  11,  the  sampled  5000  data
points  are  divided  into  five  segments,  each  representing
data over a specific time period. The performance of the
number  of  vehicles,  V2I  communication  rate,  and  V2V
communication  success  rate  are  analyzed  for  each  time
period. During the first time period, the V2V communi-
cation success rate exhibits a higher frequency of outliers,
which can be attributed to the environmental oscillations
observed from the instantaneous values. Although the V2I
communication rate occasionally shows outliers, but still
be within a controllable range. Overall, as the number of
vehicles  increases  gradully,  the  V2I  rate  and  the  V2V
success  rate  appear  to  decline  gradually.  Their  values
in  each  time  period  remain  relatively  stable  with  few
outliers, demonstrating the robustness of the algorithm.
## VII.  CONCLUSIONS
In  this  paper,  we  started  with  the  reason  that  centralized
resource allocation methods outperform distributed ones, and

## 14
attempted to integrate GNN with DRL to enable each agent to
acquire more information from local observations. To address
the issue that GNNs are typically deployed on a global scale
and struggle to adapt to dynamic graph structures, we proposed
a  novel  graph  construction  method  that  is  perfectly  suited
for vehicular networks. This method implicitly constructs the
graph network without adding extra communication overhead.
Additionally,  an  inductive  GraphSAGE  model  was  employed
to  handle  the  variability  in  the  number  of  vehicles.  Finally,
we  combined  the  proposed  GNN  model  with  a  DDQN  to
solve  the  resource  allocation  problem,  and  constructed  both
a  static  environment  with  a  fixed  number  of  vehicles  and
a  dynamic  environment  with  a  varying  number  of  vehicles
to  test  it.  Simulation  results  demonstrated  that  our  proposed
GNN  model  can  effectively  improve  the  policies  learned  by
the  agents,  achieving  better  performance  that  the  standalone
DQN method.
Based  on  theoretical  analysis  and  simulation  results,  the
conclusions can be summarized as follows:
•The  graph  construction  method  proposed  in  this  paper
ensures distributed network deployment and reduces the
decision-making time required.
•The GraphSAGE model can capture features that include
global structural information from the graph.
•The  integration  of  GNN  enables  intelligent  agents  to
capture more information from local observations, facil-
itating better decision-making.
Despite the strengths of the proposed method, there are still
areas  for  improvement.  The  GraphSAGE  model’s  use  of  an
inductive  approach  to  learn  a  general  aggregation  function
makes it challenging to adapt to the individual characteristics
of different nodes, which limits its performance. Future work
could focus on enhancing the model architecture to ensure that
the  GNN  can  adapt  to  variations  in  the  number  of  vehicles
while  extracting  more  precise  state  features.  This  could  in-
volve developing more sophisticated aggregation functions or
incorporating additional contextual information into the model.
By  addressing  these  challenges,  the  proposed  method  can
achieve even better performance and further optimize resource
allocation in vehicular networks.
## REFERENCES
[1]  A. Zanella, N. Bui, A. Castellani, L. Vangelista, and M. Zorzi, “Internet
of things for smart cities,”IEEE Internet of Things Journal, vol. 1, no. 1,
pp. 22–32, 2014.
[2]  Z.  Feng,  B.  Wang,  Z.  Chang,  T.  Hämäläinen,  Y.  Zhao,  and  F.  Hu,
“Joint  active  and  passive  beamforming  for  vehicle  localization  with
reconfigurable intelligent surfaces,” inIEEE Transactions on Intelligent
Transportation Systems, 2024. doi: 10.1109/TITS.2024.3408315.
[3]  M. Luan, B. Wang, Z. Chang, T. Hämäläinen, and F. Hu, “Robust beam-
forming design for RIS-aided integrated sensing and communication sys-
tem,” inIEEE Transactions on Intelligent Transportation Systems, vol.
24, no. 6, pp. 6227-6243, June 2023. doi: 10.1109/TITS.2023.3248145.
[4]  K.  Abboud,  H.  A.  Omar,  and  W.  Zhuang,  “Interworking  of  dsrc  and
cellular network technologies for v2x communications: A survey,”IEEE
Transactions on Vehicular Technology, vol. 65, no. 12, pp. 9457–9470,
## 2016.
[5]  J.  B.  Kenney,  “Dedicated  short-range  communications  (dsrc)  standards
in the united states,”Proceedings of the IEEE, vol. 99, no. 7, pp. 1162–
## 1182, 2011.
[6]  F.  Wu,  F.  Lyu,  J.  Ren,  P.  Yang,  K.  Qian,  S.  Gao,  and  Y.  Zhang,
“Characterizing Internet card user portraits for efficient churn prediction
model design,” inIEEE Transactions on Mobile Computing, vol. 23, no.
2, pp. 1735-1752, Feb. 2024. doi: 10.1109/TMC.2023.3241206.
[7]  N.  Lu,  N.  Cheng,  N.  Zhang,  X.  Shen,  and  J.  W.  Mark,  “Connected
vehicles:  Solutions  and  challenges,”IEEE  Internet  of  Things  Journal,
vol. 1, no. 4, pp. 289–299, 2014.
[8]  J. E. Siegel, D. C. Erb, and S. E. Sarma, “A survey of the connected ve-
hicle landscape—architectures, enabling technologies, applications, and
development  areas,”IEEE  Transactions  on  Intelligent  Transportation
Systems, vol. 19, no. 8, pp. 2391–2406, 2018.
[9]  J.  Wang,  J.  Liu,  and  N.  Kato,  “Networking  and  communications  in
autonomous   driving:   A   survey,”IEEE   Communications   Surveys   &
Tutorials, vol. 21, no. 2, pp. 1243–1274, 2019.
[10]  G.   Luo,   C.   Shao,   N.   Cheng,   H.   Zhou,   H.   Zhang,   Q.   Yuan,   and
J. Li, “EdgeCooper: Network-aware cooperative LiDAR perception for
enhanced  vehicular  awareness,”  inIEEE  Journal  on  Selected  Areas
in   Communications,   vol.   42,   no.   1,   pp.   207-222,   Jan.   2024.   doi:
## 10.1109/JSAC.2023.3322764.
[11]  W.  Wang,  N.  Cheng,  M.  Li,  T.  Yang,  C.  Zhou,  C.  Li,  and  F.  Chen,
“Value matters: A novel value of information-based resource scheduling
method for CAVs,” inIEEE Transactions on Vehicular Technology, vol.
73, no. 6, pp. 8720-8735, June 2024. doi: 10.1109/TVT.2024.3355119.
[12]  Z.  Shao,  Q.  Wu,  P.  Fan,  N.  Cheng,  Q.  Fan,  and  J.  Wang,  “Semantic-
Aware Resource Allocation Based on Deep Reinforcement Learning for
5G-V2X HetNets,”IEEE Communications Letters, pp. 1–1, 2024.
[13]  Q. Wu, W. Wang, P. Fan, Q. Fan, J. Wang, and K. B. Letaief, “URLLC-
Awared  Resource  Allocation  for  Heterogeneous  Vehicular  Edge  Com-
puting,”IEEE Transactions on Vehicular Technology, vol. 73, no. 8, pp.
## 11789–11805, 2024.
[14]  M.  H.  C.  Garcia,  A.  Molina-Galan,  M.  Boban,  J.  Gozalvez,  B.  Coll-
Perales, T.   ̧Sahin, and A. Kousaridas, “A tutorial on 5g nr v2x commu-
nications,”IEEE  Communications  Surveys  &  Tutorials,  vol.  23,  no.  3,
pp. 1972–2026, 2021.
[15]  K.  Sehla,  T.  M.  T.  Nguyen,  G.  Pujolle,  and  P.  B.  Velloso,  “Resource
allocation  modes  in  c-v2x:  From  lte-v2x  to  5g-v2x,”IEEE  Internet  of
Things Journal, vol. 9, no. 11, pp. 8291–8314, 2022.
[16]  C. Zhang, W. Zhang, Q. Wu, P. Fan, Q. Fan, J. Wang, and K. B. Letaief,
“Distributed Deep Reinforcement Learning Based Gradient Quantization
for Federated Learning Enabled Vehicle Edge Computing,”IEEE Inter-
net of Things Journal, pp. 1–1, 2024.
[17]  Q. Wu, W. Wang, P. Fan, Q. Fan, H. Zhu, and K. B. Letaief, “Cooperative
Edge Caching Based on Elastic Federated and Multi-Agent Deep Rein-
forcement Learning in Next-Generation Networks,”IEEE Transactions
on  Network  and  Service  Management,  vol.  21,  no.  4,  pp.  4179–4196,
## 2024.
[18]  Q.  Wang,  D.  O.  Wu,  and  P.  Fan,  “Delay-Constrained  Optimal  Link
Scheduling  in  Wireless  Sensor  Networks,”IEEE  Transactions  on  Ve-
hicular Technology, vol. 59, no. 9, pp. 4564–4577, 2010.
[19]  R. Deng, Y. Zhang, H. Zhang, B. Di, H. Zhang, H. V. Poor, and L. Song,
“Reconfigurable Holographic Surfaces for Ultra-Massive MIMO in 6G:
Practical  Design,  Optimization  and  Implementation,”IEEE  Journal  on
Selected Areas in Communications, vol. 41, no. 8, pp. 2367–2379, 2023,
doi: 10.1109/JSAC.2023.3288248.
[20]  Y. Lin, H. Zhao, X. Ma, Y. Tu, and M. Wang, “Adversarial Attacks in
Modulation  Recognition  With  Convolutional  Neural  Networks,”IEEE
Transactions  on  Reliability,  vol.  70,  no.  1,  pp.  389–401,  2021,  doi:
## 10.1109/TR.2020.3032744.
[21]  S.  A.  Ashraf,  R.  Blasco,  H.  Do,  G.  Fodor,  C.  Zhang,  and  W.  Sun,
“Supporting  vehicle-to-everything  services  by  5g  new  radio  release-16
systems,”IEEE Communications Standards Magazine, vol. 4, no. 1, pp.
## 26–32, 2020.
[22]  R. Zhang, K. Xiong, H. Du, D. Niyato, J. Kang, X. Shen, and H. V. Poor,
“Generative AI-enabled vehicular networks: Fundamentals, framework,
and  case  study,”  inIEEE  Network,  vol.  38,  no.  4,  pp.  259-267,  July
- doi: 10.1109/MNET.2024.3391767.
[23]  F. Wu, F. Lyu, H. Wu, J. Ren, Y. Zhang, and X. Shen, “Characterizing
user  association  patterns  for  optimizing  small-cell  edge  system  perfor-
mance,” inIEEE Network, vol. 37, no. 3, pp. 210-217, May/June 2023.
doi: 10.1109/MNET.121.2200089.
[24]  W. Zhuang, Q. Ye, F. Lyu, N. Cheng, and J. Ren, “SDN/NFV-empowered
future IoV with enhanced communication, computing, and caching,” in
Proceedings of the IEEE, vol. 108, no. 2, pp. 274-291, Feb. 2020. doi:
## 10.1109/JPROC.2019.2951169.
[25]  Y. Chen, Z. Chang, G. Min, S. Mao, and T. Hämäläinen, “Joint optimiza-
tion of sensing and computation for status update in mobile edge com-

## 15
puting systems,” inIEEE Transactions on Wireless Communications, vol.
22, no. 11, pp. 8230-8243, Nov. 2023. doi: 10.1109/TWC.2023.3261338.
[26]  N.  Cheng,  F.  Lyu,  W.  Quan,  C.  Zhou,  H.  He,  W.  Shi,  and  X.  Shen,
“Space/Aerial-Assisted  Computing  Offloading  for  IoT  Applications:  A
Learning-Based  Approach,”IEEE  Journal  on  Selected  Areas  in  Com-
munications, vol. 37, no. 5, pp. 1117–1129, 2019.
[27]  R.  Zhang,  K.  Xiong,  Y.  Lu,  B.  Gao,  P.  Fan,  and  K.  B.  Letaief,  “Joint
Coordinated   Beamforming   and   Power   Splitting   Ratio   Optimization
in  MU-MISO  SWIPT-Enabled  HetNets:  A  Multi-Agent  DDQN-Based
Approach,”IEEE  Journal  on  Selected  Areas  in  Communications,  vol.
40, no. 2, pp. 677–693, 2022.
[28]  D.  Zhai,  R.  Zhang,  L.  Cai,  B.  Li,  and  Y.  Jiang,  “Energy-efficient  user
scheduling and power allocation for noma-based wireless networks with
massive iot devices,”IEEE Internet of Things Journal, vol. 5, no. 3, pp.
## 1857–1868, 2018.
[29]  R.  Zhang,  K.  Xiong,  Y.  Lu,  P.  Fan,  D.  W.  K.  Ng,  and  K.  B.  Letaief,
“Energy efficiency maximization in RIS-assisted SWIPT networks with
RSMA:  A  PPO-based  approach,”  inIEEE  Journal  on  Selected  Areas
in  Communications,  vol.  41,  no.  5,  pp.  1413-1430,  May  2023.  doi:
## 10.1109/JSAC.2023.3240707.
[30]  S.  Yue,  S.  Zeng,  L.  Liu,  Y.  C.  Eldar,  and  B.  Di,  “Hybrid  Near-
Far  Field  Channel  Estimation  for  Holographic  MIMO  Communica-
tions,”IEEE  Transactions  on  Wireless  Communications,  2024,  doi:
## 10.1109/TWC.2024.3433491.
[31]  Y. Xiao, J. Liu, J. Wu, and N. Ansari, “Leveraging deep reinforcement
learning for traffic engineering: A survey,”IEEE Communications Sur-
veys & Tutorials, vol. 23, no. 4, pp. 2064–2097, 2021.
[32]  Z. Zhao, S. Bu, T. Zhao, Z. Yin, M. Peng, Z. Ding, and T. Q. S. Quek,
“On the design of computation offloading in fog radio access networks,”
IEEE  Transactions  on  Vehicular  Technology,  vol.  68,  no.  7,  pp.  7136–
## 7149, 2019.
[33]  Y. Lin, M. Wang, X. Zhou, G. Ding, and S. Mao, “Dynamic spectrum
interaction of UAV flight formation communication with priority: A deep
reinforcement  learning  approach,”  inIEEE  Transactions  on  Cognitive
Communications and Networking, vol. 6, no. 3, pp. 892-903, Sept. 2020.
doi: 10.1109/TCCN.2020.2973376.
[34]  Y.  Lin,  Y.  Tu,  Z.  Dou,  L.  Chen,  and  S.  Mao,  “Contour  Stella  image
and deep learning for signal recognition in the physical layer,” inIEEE
Transactions on Cognitive Communications and Networking, vol. 7, no.
1, pp. 34-46, March 2021. doi: 10.1109/TCCN.2020.3024610.
[35]  R.  Sun,  N.  Cheng,  C.  Li,  F.  Chen,  and  W.  Chen,  “Knowledge-Driven
Deep  Learning  Paradigms  for  Wireless  Network  Optimization  in  6G,”
IEEE Network, vol. 38, no. 2, pp. 70–78, 2024.
[36]  K.  Qi,  Q.  Wu,  P.  Fan,  N.  Cheng,  Q.  Fan,  and  J.  Wang,  “Recon-
figurable   Intelligent   Surface   Assisted   VEC   Based   on   Multi-Agent
Reinforcement  Learning,”IEEE  Communications  Letters,  2024,  doi:
## 10.1109/LCOMM.2024.3451182.
[37]  J. Shen, N. Cheng, X. Wang, F. Lyu, W. Xu, Z. Liu, K. Aldubaikhy, and
X. Shen, “RingSFL: An adaptive split federated learning towards taming
client heterogeneity,” inIEEE Transactions on Mobile Computing, vol.
23, no. 5, pp. 5462-5478, May 2024. doi: 10.1109/TMC.2023.3309633.
[38]  C.  Guo,  L.  Liang,  and  G.  Y.  Li,  “Resource  allocation  for  low-latency
vehicular  communications:  An  effective  capacity  perspective,”IEEE
Journal on Selected Areas in Communications, vol. 37, no. 4, pp. 905–
## 917, 2019.
[39]  M.   Zhang   and   Y.   Chen,   “Link   prediction   based   on   graph   neural
networks,”  inNeural  Information  Processing  Systems,  2018.  [Online].
Available: https://api.semanticscholar.org/CorpusID:3573161
[40]  T.  Kipf  and  M.  Welling,  “Semi-supervised  classification  with  graph
convolutional  networks,”ArXiv,  vol.  abs/1609.02907,  2016.  [Online].
Available: https://api.semanticscholar.org/CorpusID:3144218
[41]  M.   Zhang,   Z.   Cui,   M.   Neumann,   and   Y.   Chen,   “An   end-to-end
deep  learning  architecture  for  graph  classification,”  inAAAI  Confer-
ence  on  Artificial  Intelligence,  2018.  [Online].  Available:  https://api.
semanticscholar.org/CorpusID:4770492
[42]  W.   L.   Hamilton,   Z.   Ying,   and   J.   Leskovec,   “Inductive   represen-
tation   learning   on   large   graphs,”   inNeural   Information   Process-
ing  Systems,  2017.  [Online].  Available:  https://api.semanticscholar.org/
CorpusID:4755450
[43]  W.  Sun,  E.  G.  Ström,  F.  Brännström,  K.  C.  Sou,  and  Y.  Sui,  “Radio
resource management for d2d-based v2v communication,”IEEE Trans-
actions on Vehicular Technology, vol. 65, no. 8, pp. 6636–6650, 2016.
[44]  Q. Wei, L. Wang, Z. Feng, and Z. Ding, “Wireless resource management
in  lte-u  driven  heterogeneous  v2x  communication  networks,”IEEE
Transactions  on  Vehicular  Technology,  vol.  67,  no.  8,  pp.  7508–7522,
## 2018.
[45]  P.  Wang,  B.  Di,  H.  Zhang,  K.  Bian,  and  L.  Song,  “Cellular  v2x
communications in unlicensed spectrum: Harmonious coexistence with
vanet in 5g systems,”IEEE Transactions on Wireless Communications,
vol. 17, no. 8, pp. 5212–5224, 2018.
[46]  X. Li, L. Ma, Y. Xu, and R. Shankaran, “Resource allocation for d2d-
based v2x communication with imperfect csi,”IEEE Internet of Things
Journal, vol. 7, no. 4, pp. 3545–3558, 2020.
[47]  F. Abbas, P. Fan, and Z. Khan, “A novel low-latency v2v resource alloca-
tion scheme based on cellular v2x communications,”IEEE Transactions
on  Intelligent  Transportation  Systems,  vol.  20,  no.  6,  pp.  2185–2197,
## 2019.
[48]  W.  Chen,  L.  Dai,  K.  B.  Letaief,  and  Z.  Cao,  “A  unified  cross-layer
framework for resource allocation in cooperative networks,”IEEE Trans-
actions on Wireless Communications, vol. 7, no. 8, pp. 3000–3012, 2008.
[49]  Y. J. Zhang and K. B. Letaief, “Adaptive resource allocation and schedul-
ing  for  multiuser  packet-based  OFDM  networks,”  in2004  IEEE  Inter-
national  Conference  on  Communications  (IEEE  Cat.  No.04CH37577),
vol. 5, 2004, pp. 2949–2953.
[50]  K. Xiong, C. Chen, G. Qu, P. Fan, and K. B. Letaief, “Group cooperation
with  optimal  resource  allocation  in  wireless  powered  communication
networks,”IEEE  Transactions  on  Wireless  Communications,  vol.  16,
no. 6, pp. 3840–3853, 2017.
[51]  T. Li, P. Fan, Z. Chen, and K. B. Letaief, “Optimum transmission policies
for  energy  harvesting  sensor  networks  powered  by  a  mobile  control
center,”IEEE Transactions on Wireless Communications, vol. 15, no. 9,
pp. 6132–6145, 2016.
[52]  J.  Zhang,  P.  Fan,  and  K.  B.  Letaief,  “Network  coding  for  efficient
multicast  routing  in  wireless  ad-hoc  networks,”IEEE  Transactions  on
Communications, vol. 56, no. 4, pp. 598–607, 2008.
[53]  Z. Yao, J. Jiang, P. Fan, Z. Cao, and V. O. K. Li, “A neighbor-table-based
multipath routing in ad hoc networks,” inProc. 57th IEEE Semiannual
Vehicular Technology Conference, 2003. VTC 2003-Spring, vol. 3, 2003,
pp. 1739–1743.
[54]  H.  Ye,  G.  Y.  Li,  and  B.-H.  F.  Juang,  “Deep  reinforcement  learning
based resource allocation for v2v communications,”IEEE Transactions
on Vehicular Technology, vol. 68, no. 4, pp. 3163–3173, 2019.
[55]  X. Wang, Y. Zhang, R. Shen, Y. Xu, and F.-C. Zheng, “Drl-based energy-
efficient resource allocation frameworks for uplink noma systems,”IEEE
Internet of Things Journal, vol. 7, no. 8, pp. 7279–7294, 2020.
[56]  X. Zhang, M. Peng, S. Yan, and Y. Sun, “Deep-reinforcement-learning-
based mode selection and resource allocation for cellular v2x communi-
cations,”IEEE Internet of Things Journal, vol. 7, no. 7, pp. 6380–6391,
## 2020.
[57]  Y.  Yuan,  G.  Zheng,  K.  Wong,  and  K.  B.  Letaief,  “Meta-reinforcement
learning   based   resource   allocation   for   dynamic   v2x   communica-
tions,”IEEE   Transactions   on   Vehicular   Technology,   vol.   70,   pp.
8964–8977,  2021.  [Online].  Available:  https://api.semanticscholar.org/
CorpusID:237600245
[58]  M.  Lee,  G.  Yu,  and  G.  Y.  Li,  “Graph  embedding-based  wireless  link
scheduling with  few  training samples,”IEEE Transactions  on Wireless
Communications, vol. 20, no. 4, pp. 2282–2294, 2021.
[59]  T.  Chen,  X.  Zhang,  M.  You,  G.  Zheng,  and  S.  Lambotharan,  “A  gnn-
based supervised learning framework for resource allocation in wireless
iot networks,”IEEE Internet of Things Journal, vol. 9, no. 3, pp. 1712–
## 1724, 2022.
[60]  J. Guo and C. Yang, “Learning power allocation for multi-cell-multi-user
systems with heterogeneous graph neural networks,”IEEE Transactions
on Wireless Communications, vol. 21, no. 2, pp. 884–897, 2022.
[61]  Z. Shao, Q. Wu, P. Fan, N. Cheng, W. Chen, J. Wang, and K. B. Letaief,
“Semantic-Aware  Spectrum  Sharing  in  Internet  of  Vehicles  Based  on
Deep  Reinforcement  Learning,”IEEE  Internet  of  Things  Journal,  pp.
## 1–1, 2024.
[62]  “3rd generation partnership project; technical specification group radio
access network; evolved universal terrestrial radio access (e-utra); further
advancements  for  e-utra  physical  layer  aspects  (release  9).”  [Online].
Available: https://api.semanticscholar.org/CorpusID:16652630
[63]  M. I. Ashraf, M. Bennis, C. Perfecto, and W. Saad, “Dynamic proximity-
aware resource allocation in vehicle-to-vehicle (v2v) communications,”
in2016 IEEE Globecom Workshops (GC Wkshps), 2016, pp. 1–6.
[64]  Z. Zheng, X. Shi, L. He, H. Jin, S. Wei, H. Dai, and X. Peng, “Feluca:
A  two-stage  graph  coloring  algorithm  with  color-centric  paradigm  on
GPU,” inIEEE Transactions on Parallel and Distributed Systems, vol.
32, no. 1, pp. 160-173, 1 Jan. 2021. doi: 10.1109/TPDS.2020.3014173.
[65]  Z. Zheng, B. Du, C. Zhao, and P. Xie, “Path merging based betweenness
centrality  algorithm  in  delay  tolerant  networks,”  inIEEE  Journal  on
Selected Areas in Communications, vol. 41, no. 10, pp. 3133-3145, Oct.
- doi: 10.1109/JSAC.2023.3310071.

## SCIENCE CHINA
## Information Sciences
## May 2026, Vol. 69, Iss. 5, 152204:1–152204:14
https://doi.org/10.1007/s11432-025-4821-6
c
## S
cience China Press 2026info.scichina.comlink.springer.com
## .
## R
## ESEARCH PAPER
## .
Optimized stochastic resource allocation using graph
n
eural networks
Qing WANG, Yujue WANG, Bin XIN
## *
, Haoran WANG & Jia ZHANG
School of Automation, Beijing Institute of Technology, Beijing 100081, China
Received 3 July 2025/Revised 5 September 2025/Accepted 9 October 2025/Published online 23 March 2026
AbstractStochastic resource allocation is essential in optimizing decision-making processes across various domains. This study exam-
ines a representative instance of stochastic resource allocation (heterogeneous resource allocation and task assignment), where efficient
utilization and coordination of diverse resources are critical for enhancing system-level performance. Despite extensive research on re-
source allocation, challenges persist owing to the inherent complexity of the problem, particularly in modeling the intricate relationships
among different resource types and tasks. To address these challenges, this study proposes a heterogeneous resource allocation graph
neural network with greedy construction algorithm (HRAGNN-GCA), which integrates graph neural networks with a greedy algorithm.
The model incorporates resource-task matching probabilities and resource collaboration factors within its message-passing mechanism
and employs a greedy algorithm to efficiently construct allocation schemes. Experimental results indicate that compared with existing
heuristic methods, the proposed approach achieves notable improvements in both allocation quality and computational efficiency. Fur-
thermore, comprehensive evaluations across various problem scales and scenarios confirmed the effectiveness and generalization capability
of HRAGNN-GCA, particularly in large-scale instances.
Keywordsstochastic resource allocation, heterogeneous resource assignment, graph neural networks, greedy algorithm
CitationWang Q, Wang Y J, Xin B, et al. Optimized stochastic resource allocation using graph neural networks. Sci China Inf Sci,
2026, 69(5): 152204, https://doi.org/10.1007/s11432-025-4821-6
## 1  Introduction
Stochastic resource allocation [1–3] is a problem in which the resources assigned to a task may fail probabilistically
to complete the assigned tasks. The defining characteristic of stochastic resources is that they do not guarantee the
successful completion of a task and their effectiveness can be quantified probabilistically. Accordingly, a stochastic
resource allocation scheme must be determined based on the probability of the occurrence of relevant random events.
Specifically, after a resource is allocated to a task, the successful completion of the task is a random event, typically
represented by the probability of success.
Stochastic resource allocation plays a fundamental role in optimizing decision-making processes across various
domains, including logistics, communication networks, and energy management [4,5]. In numerous real-world sce-
narios, resource allocation must be performed under uncertainty, where factors, such as incomplete information and
probabilistic constraints have a significant impact on the decision-making strategies [6]. Traditional deterministic
optimization approaches often fail to effectively accommodate such uncertainties, highlighting the need for stochas-
tic optimization techniques. These methods, which incorporate probabilistic modeling and adaptive strategies, have
been widely applied to solve resource allocation problems [7,8].
Among these, heterogeneous resource and task assignments represent a typical and challenging instance of stochas-
tic resource allocation, where the efficient coordination of diverse resources is critical for enhancing the overall system
performance [9]. In complex environments, such as smart grids, large-scale logistics, and intelligent service systems,
the dynamic and uncertain nature of resource availability and task demands make high-quality allocation strategies
particularly important [10].
Although classic resource task assignment problems have been studied extensively, various optimization methods
have been proposed, including improved genetic algorithms (GA) [11–13 ], enhanced particle swarm optimization
## (
PSO) [14, 15 ], hybrid techniques that combine multiple optimization approaches [16, 17 ] and other intelligent
optimization strategies [18–20 ]. Incorporating heterogeneous resource collaboration into a trad
itional assignment
- Corresponding author (email: brucebin@bit.edu.cn)

Wang Q, et al.  Sci China Inf SciMay 2026, Vol. 69, Iss. 5, 152204:2
framework significantly increases the complexity of the problem, thereby posing new challenges. Multi-objective
optimization improvements, such as the MOEA/D algorithm [21, 22 ] and reinforcement learning methods [23, 24 ]
have also been introduced to enhance the intelligence of assignment strategies.  However, introducing resource
heterogeneity and interactions further expands the solution space, making the problem more complex.
Since the mid-20th century, research on resource allocation problems has resulted in the development of various
models and optimization algorithms, driving their dynamic formalization [25]. However, traditional methods often
focus on simplified resource-task matching, while neglecting the complex cooperative relationships among diverse
resource types. Bogdanowicz et al. were among the first to introduce multitype resource assignment modeling and
formulated it as a combinatorial optimization problem involving multiple resource types and tasks [26]. Subsequent
r
esearch has deepened this direction by introducing various solution strategies, including differential evolution
algorithms [27], heuristic algorithms that incorporate marginal benefits [28,29 ], reinforcement learning approaches
[30  , 31 ], and other heuristic methods [32]. The author previously proposed a fast heuristic algorithm (KCH) to
obtain effective solutions for multistage S-WTA problems [33]. Although these methods have made progress in
improving assignment efficiency and computational performance, challenges remain in scalability, computational
efficiency, and adaptability to dynamic environments, necessitating further breakthroughs.
In recent years, graph neural networks (GNNs) have emerged as powerful tools for solving combinatorial optimiza-
tion problems, owing to their ability to capture complex relational structures [34,35 ]. Representative models include
g
raph convolutional networks (GCN) [36], graph attention networks (GAT) [37], and GraphSAGE [38], which have
a
chieved remarkable success in areas, such as traffic prediction [39, 40 ], healthcare [41, 42 ], recommendation sys-
tems [43,44 ], social network analysis [45,46 ], and combinatorial optimization [47–50 ]. In resource task assignment
scenarios, GNNs have been applied to scheduling and allocation problems [51–57 ], offering a data-driven optimiza-
tion paradigm. However, heterogeneous resource assignment involves complex multitype interactions, making it
crucial to model the probabilistic dependencies between resource availability, collaboration, and task demands. In
addition, maintaining computational efficiency in large-scale instances remains a significant challenge when applying
GNNs to such problems. Luo et al. [58] investigated the joint spectrum allocation and power-control problem for
multi-UAV radar perception networks, employing GAT and mean aggregation for feature aggregation. However,
the computation of attention coefficients resulted in a complex model that was unsuitable for real-time random re-
source allocation tasks with stringent requirements. Peng et al. [50] compared the expressive powers of Vertex-GNN
and Edge-GNN by utilizing vertex features for end-to-end outputs to generate resource allocation results directly.
However, they did not address the weighting of the initial matching probabilities in randomized resource allocation
problems.
This study proposes a GNN-based approach for solving the heterogeneous resource assignment problem by lever-
aging a domain knowledge-infused specialized network model. Contrary to conventional GNN architectures, the
proposed model explicitly incorporates resource-task matching probabilities and resource collaboration factors as
attention weights to enhance information aggregation. Furthermore, an efficient allocation algorithm that combines
GNN-based inference with a greedy optimization mechanism to achieve a balance between computational efficiency
and solution quality is proposed. Experimental validation against various benchmark methods demonstrated that
the proposed approach achieved superior performance in terms of both allocation quality and computational cost.
The contributions of this study are as follows: (1) a probability-enhanced GNN model is proposed to solve the
heterogeneous resource assignment problem, where probabilistic information is leveraged to guide the learning pro-
cess, improving adaptability and generalization in resource task allocation tasks; (2) a hybrid learning-heuristic
allocation algorithm is designed, integrating GNN-based inference with greedy optimization to fully exploit the ad-
vantages of both approaches, achieving a balance between solution quality and computational efficiency; and (3) a
comprehensive evaluation is conducted to demonstrate the effectiveness of the proposed method across different
scenarios.
2  Problem description and modeling
The heterogeneous resource assignment problem is an extension of traditional resource-task allocation problems
involving the joint allocation of various heterogeneous resources to multiple tasks. Contrary to conventional as-
signment problems, this scenario requires consideration of both the matching between resources and tasks and the
collaborative relationships among different resource types. The goal is to allocate diverse resources effectively to
maximize the overall task completion performance under resource constraints.
This problem involves coordinating allocations among different types, performances, and capabilities of resources,
and multiple tasks to achieve optimal system-level objectives. Complexity arises from the need to consider the

Wang Q, et al.  Sci China Inf SciMay 2026, Vol. 69, Iss. 5, 152204:3
heterogeneity of resources, such as the effectiveness of certain resources for specific tasks, collaborative capabilities
among resource types, and the importance or priority levels of different tasks. In addition, resource limitations
further increase the difficulty of solving the problem. Next, the problem and mathematical modeling approach are
introduced in detail.
2.1  Problem description and notation
The heterogeneous resource assignment problem focuses on the intelligent allocation of resources to maximize overall
task completion benefits. The core challenge lies in establishing a coordinated allocation scheme among multiple
tasks and resource types to maximize task performance while efficiently utilizing the available resources.
Assume that there areTtasks denoted by indices 1,2, . . . , t, . . . , T. In terms of resources, there are two types
of resources (ResourceAand ResourceB), denoted by indices 1,2, . . . , a, . . . , Aand 1,2, . . . , b, . . . , B, respectively.
Here,trepresents thet-th task,arepresents thea-th ResourceA, andbrepresents theb-th ResourceB. The
allocation should consider the matching probabilities between ResourceAand tasks, the contribution probabilities
between ResourceBand tasks, and the collaboration relationships between ResourceAand ResourceB.  The
solution process seeks to allocate resources to maximize the overall task performance. For clarity, the variables used
in the modeling process are listed in Table1.
## T
he ultimate goal is to achieve effective resource allocation and improve the overall system performance by
solving the allocation of ResourceA-ResourceB-task triplets. The following key assumptions are made during the
problem-solving process [29].
## A
ssumption 1.One of ResourceAor ResourceBcan only be assigned to one task.
In real-world scenarios, a resource may potentially participate in multiple tasks simultaneously; for model sim-
plification, such scenarios are treated as multiple independent resources at the same location, each assigned to a
single task. A classic example of stochastic resource allocation is the weapon-target assignment problem. Bog-
danowicz [59] mentioned that each sensor-weapon pair can be assigned to at most one target. Xin et al. [20] noted
that every weapon can shoot only one target simultaneously, because the majority of actual weapons can shoot
only one target once. In addition, a weapon capable of simultaneously engaging multiple targets can be treated as
separate weapons. Similarly, when a resource needs to be allocated to multiple tasks, it can be considered having
multiple independent resources for distribution.
Assumption 2.A single task can be supported by multiple ResourceAand multiple ResourceBsimultaneously.
This assumption fully considers the complexity of real-world heterogeneous resource management scenarios and
provides a reasonable basis for modeling. For example, in the weapon-target assignment problem, multiple missiles
(resources) are required to intercept a high-value target (task).
2.2  Mathematical programming model
Based on the above description and analysis, a mathematical programming model is formulated to better understand
and address the heterogeneous resource assignment problem.
The primary objective is to maximize task performance using an effective allocation strategy with limited re-
sources. Accordingly, the following objective function is formulated:
## J=
## P
## T
t=1
v
t
## 
## 
## 1−
## Q
a∈Φ
t
## A
## (1−p
at
## )
## 
## 
## 
## 1−
## Q
b∈Φ
t
## B
## (1−q
bt
## )
## 
## P
## T
t=1
v
t
## ,(1)
where Φ
t
## A
represents the set of ResourceAinvolved in all assignments for tasktand Φ
t
## B
represents the set of
ResourceBinvolved in all assignments for taskt.
The constraints specify that each resource can be assigned to at most one task, i.e., no single resource can be
allocated to multiple tasks. The constraints are as follows:
s.t.
## (
b
i
## 6=b
j
## ,∀i6=j,
a
i
## 6=a
j
## ,∀i6=j.
## (2)
In this context, the heterogeneous resource assignment problem can be considered an extension of traditional
resource task assignment problems. As such combinatorial problems are generally NP-complete, the heterogeneous
resource assignment problem inherits at least the same level of computational complexity.

Wang Q, et al.  Sci China Inf SciMay 2026, Vol. 69, Iss. 5, 152204:4
Table 1Variable descriptions.
Variable symbolVariable meaningVariable description
ATotal number of ResourceAResourceAindices: 1,2, . . . , a, . . . , A
BTotal number of ResourceBResourceBindices: 1,2, . . . , b, . . . , B
TNumber of tasksTask indices: 1,2, . . . , t, . . . , T
## Φ
## A
Set of ResourceAindices{1,2, . . . , a, . . . , A}
## Φ
## B
Set of ResourceBindices{1,2, . . . , b, . . . , B}
## Φ
## T
Set of task indices{1,2, . . . , t, . . . , T}
## P= [p
at
## ]
## A×T
ResourceA-taskp
at
represents the probability that
matching probability matrixResourceAasupports taskt
## Q= [q
bt
## ]
## B×T
ResourceB-taskq
bt
represents the probability that
contribution probability matrixResourceBbcontributes to taskt
## M= [m
ab
## ]
## A×B
Resource collaborationm
ab
indicates whether ResourceAaand
relationship matrixResourceBbcan collaborate (1 if yes, 0 if no)
## V= [v
t
## ]
## 1×T
Task importance matrixv
t
represents the importance of taskt
## X= [x
n
## ]
## N×3
## = [b
n
a
n
t
n
## ]
## N×3
Allocation result
x
n
represents then-th resource-task assignment,
whereb
n
## ,a
n
## ,t
n
represent the indices of ResourceB,
ResourceA, and task in then-th assignment
## Φ
t
## A
## =
## {
a
t
## 1
, a
t
## 2
, . . . , a
t
n
t
## }
Set of ResourceAindicesa
t
i
represents the index of thei-th ResourceA
assigned to tasktinallocated to taskt,n
t
represents the
the allocation resultnumber of assignments related to taskt
## Φ
t
## B
## =
## {
b
t
## 1
, b
t
## 2
, . . . , b
t
n
t
## }
Set of ResourceAindices assigned tob
t
i
represents index of thei-th
tasktin the allocation resultResourceBallocated to taskt
## G= (V, E)
Undirected graphVrepresents the set of nodes
representation of the problemandErepresents the set of edges
VSet of nodes
Includes ResourceAnodes, ResourceBnodes,
and task nodes, with a total ofA+B+Tnodes
ESet of edges
Includes ResourceA-task matching probability
edges, ResourceB-task contribution probability
edges, and collaboration relationship edges,
with a total of (A+B)T+ABedges
3  Algorithm design based on graph neural networks
To address the heterogeneous resource assignment problem, it is crucial to first represent it as a graph-based
structure that allows the leveraging of graph-based algorithms for an effective solution. This approach helps manage
the complexity introduced by the heterogeneity of resources and their interactions.
The heterogeneous resource assignment problem can be effectively represented using a graph structure, where
nodes correspond to ResourceA, ResourceB, and tasks, and the edges represent the relationships between these
entities, such as matching probabilities, contribution probabilities, and collaboration capabilities. This graph rep-
resentation facilitates the application of GNN to analyze and improve resource allocation.
The heterogeneous resource allocation graph neural network with greedy construction algorithm (HRAGNN-
GCA) consists of two key components.
Design of the GNN:A GNN tailored specifically for the heterogeneous resource assignment problem is designed
to achieve more accurate feature extraction. This network aims to exploit the information of nodes and edges fully,
thereby enhancing the representational capacity of the problem graph. By integrating the node and edge features,
the network can effectively capture the complex relationships inherent in the resource-task assignment problem and
compute the importance of the edges during the allocation process.
Solution construction:After processing with the GNN, the enhanced graph is fused with the original graph
to fully utilize the edge information before and after processing. Subsequently, a greedy algorithm is employed to
rapidly generate an optimal solution and improve the efficiency of the assignment decision-making process.
The overall process of the solution algorithm is shown in Figure1.
## T
his algorithmic strategy integrates the advantages of GNN in feature reconstruction with the efficiency of
greedy algorithms in solution construction, thereby providing a robust framework for addressing the heterogeneous
resource assignment problem. The proposed approach provides an effective solution to this problem by leveraging
complementary strengths.

Wang Q, et al.  Sci China Inf SciMay 2026, Vol. 69, Iss. 5, 152204:5
Figure 1(Color online) Solution process based on the graph neural network algorithm.
3.1  GNN model for heterogeneous resource assignment
In this study, a specialized GNN model called the heterogeneous resource allocation GNN (HRAGNN) was designed
for the heterogeneous resource assignment problem. This model is inspired by the graph isomorphism network (GIN)
and attention mechanism. However, contrary to the traditional attention mechanism, which computes weighted
values, the proposed approach directly utilizes the ResourceB-task contribution probability and ResourceA-task
matching probability to determine the weight of the information transmission.
The node representation update formula for the model is as follows:
x
## ′
i
## =h
## Θ
## 
## 
## (1 +ǫ)x
i
## +
## 1
|N(i)|
## X
j∈N(i)
α
ij
x
j
## 
## 
## ,(3)
wherex
## ′
i
represents the updated feature vector of nodei;N(i) denotes the set of neighbors of nodei;h
## Θ
represents
the nonlinear transformation function for feature transformation, which in this case is implemented using an multi-
layer perceptron (MLP);ǫdenotes a learnable parameter; andα
ij
is determined by the ResourceB-task contribution
probability and the ResourceA-task matching probability, which control the weight of information propagation.
In the heterogeneous resource assignment problem, the interaction relationships among ResourceA, ResourceB,
and the tasks are complex, and the manner in which information is propagated between nodes directly affects the
final allocation decision. Traditional GNN models use uniform weights or learning-based attention mechanisms to
aggregate neighboring information. However, the proposed model introduces a probability-based calculation forα
ij
that eliminates the need for explicit weight learning. This approach aligns information propagation with the actual
requirements of the resource-task assignment problem. For example, ResourceAwith a higher matching probability
can guide information aggregation more effectively. Compelling another neural network to learn inherently known
correlations not only increases model complexity and training burden but may also result in overfitting, especially
when data are limited.  By simplifying the model architecture and directly utilizing matching probabilities as
α
ij
, HRAGNN mitigates these challenges, allowing the model to focus its capacity on learning other essential
transformations.
Compared with traditional GNN models, the proposed model more precisely captures the key factors in the
heterogeneous resource assignment problem, making it more suitable for real-world application scenarios.

Wang Q, et al.  Sci China Inf SciMay 2026, Vol. 69, Iss. 5, 152204:6
Table 2Initial feature descriptions.
Type of nodes or edgesFeature representationFeature description
Task node[v
t
## ,0,0]
Task nodes are encoded using one-hot
encoding and multiplied by the task importance
ResourceBnode[0,1,0]
ResourceBnodes are encoded using
one-hot encoding
ResourceAnode[0,0,1]
ResourceAnodes are encoded using
one-hot encoding
ResourceA-Task
## [p
at
## ,0,0]
One-hot encoding is used and
matching probability edgemultiplied by the matching probability
ResourceB-Task
[0, q
bt
## ,0]
One-hot encoding is used and
contribution probability edgemultiplied by the contribution probability
ResourceA-ResourceB
[0,0, m
ab
## ]
One-hot encoding is used and
collaboration relationship edgemultiplied by the collaboration relationship
3.2  Feature reconstruction process
First, the original features of the nodes in the graph are constructed. To differentiate between the different types
of nodes and edges, one-hot encoding was used for the features.  These nodes represent different entities, such
as ResourceA, ResourceB, and tasks, whereas the edges signify their interactions, such as matching links or
contribution relationships. Additionally, the corresponding attributes of the nodes and edges were considered. The
initial features are presented in Table2.
Next, the node features were reconstructed using the HRAGNN model. Subsequently, the edge features were
reconstructed by computing the importance of each edge in the allocation process. This is achieved by concate-
nating the features of the edge and its two connected nodes, followed by a fully connected layer to determine edge
importance. The importance of edges is central to the heterogeneous resource assignment process because it directly
reflects the significance of the allocation relationships among resources and tasks. The detailed network architecture
is shown in Figure2.
3.2.1Node feature processing
•First, the raw node features of the graph are processed. Initially, the node features are three-dimensional. An
HRAGNN convolution layer is employed, which, based on the HRAGNN message-passing mechanism, aggregates
the features of neighboring nodes and applies a nonlinear transformation through an MLP.
•In the message-passing mechanism, edge features are incorporated, where the probability information extracted
from the edge features is used as attention coefficients to perform weighted aggregation of neighboring node infor-
mation. This enhances the influence of edge information on node representations.
•The MLP in the HRAGNN convolution layer maps the aggregated three-dimensional node features to a 16-
dimensional space, followed by a nonlinear transformation using the ReLU activation function. This process updates
the node features to 16 dimensions.
3.2.2Edge feature reconstruction
•After updating the node features, the enhanced node features are utilized to reconstruct the edge features. For
each edge, the features of its two connected nodes are concatenated with its own edge features. Ultimately, each
edge feature is represented as a 35-dimensional vector (32 dimensions from the concatenation of two node features
and three dimensions from the original edge features).
•Finally, a two-layer MLP is applied to process the concatenated edge features. The Sigmoid activation function
is used to predict the edge probability, thereby completing the edge prediction task. The importance of each edge
is assessed, where values closer to 1 indicate higher importance.
Through the above process, the features of all nodes in the graph are first reconstructed. The importance of the
edges is then calculated using the reconstructed node features. This measure of importance can be used to guide
subsequent construction algorithms.

Wang Q, et al.  Sci China Inf SciMay 2026, Vol. 69, Iss. 5, 152204:7
Figure 2(Color online) Network structure.
3.3  Construction algorithm based on greedy algorithm
After calculating the importance of the edges, they are overlaid onto the edges of the original graph. This approach
considers both the initial matching and contribution probabilities as well as the edge importance outputs from the
GNN. Subsequently, for the overlaid graph, a greedy algorithm was employed to construct the allocation scheme.
The specific process is as follows.
•Step 1:Sort the tasks in descending order based on their importance values, and then construct the allocation
scheme sequentially.
•Step 2:Obtain all feasible resource-task chains for the current task, and calculate the evaluation value for
each chain by summing the values of the two edges in the chain.
•Step 3:Select the chain with the highest evaluation value and store it in the allocation scheme.
•Step 4:Remove the nodes that have been allocated. If the task is not fully allocated, proceed to the next
task and execute Step 2. If all tasks have been allocated, proceed to Step 5.
•Step 5:Once all tasks are allocated, output the final allocation scheme.
Using the above greedy algorithm, an efficient allocation scheme can be quickly generated from the graph, thereby
significantly improving the solving efficiency.
3.4  Time complexity analysis
The algorithm proposed in this study consists of two main parts, as described in Subsections 3.2 and 3.3. Therefore,
the overall time complexity is the sum of the time complexities of these two parts.
First, the feature reconstruction part described in Subsection 3.2 depends on the number of nodes and edges in
the graph structure.
•Node feature processing:For the HRAGNN convolution layer, the time complexity is generally related to
the number of nodesNand the number of neighbors for each node. In the worst case, where all different types of
nodes are fully connected, the computational complexity for this layer isO(B×(A+T) +A×(B+T) +T×(B

Wang Q, et al.  Sci China Inf SciMay 2026, Vol. 69, Iss. 5, 152204:8
Table 3Hyperparameter settings during training.
HyperparameterValue
Batch size16
OptimizerAdam
Learning rate0.002
Weight decay5×10
## −4
Loss functionBinary cross-entropy loss
Number of epochs100
+A)). Including the complexity of the ReLU activation function, which isO(B+A+T), the total complexity is
## O(A×B+A×T+B×T).
•Edge feature processing:The reconstruction of each edge’s features involves concatenating the features of
two nodes and appending the original edge features. This process has a complexity ofO(E), which, in the worst
case, becomesO(B×T+A×T).
Thus, the overall time complexity of the feature reconstruction isO(A×B+A×T+B×T).
Second, the greedy algorithm mentioned in Subsection 3.3 primarily depends on the number of tasksT, Resource
A, and ResourceB:
•Step 1:The time complexity for sorting the tasks isO(TlogT).
•Step 2:The evaluation of chains for each task involves checking all feasible ResourceA-ResourceB-task
chains, with a time complexity ofO(A×B) for a single task. Thus, the time complexity for Step 2 isO(A×B×T).
In summary, the overall time complexity wasO(A×(B+T) +B×(A+T) +T×(A+B))+O(TlogT) +O(A×
B×T). When the magnitudes ofA,B, andTare similar and high, the overall time complexity is approximately
## O(A×B×T).
4  Experiments and results analysis
The neural network model used during the inference stage must be trained. Comparative experiments and ablation
studies are conducted to evaluate the performance of the model. After training, the model was employed to solve
the heterogeneous stochastic resource allocation problem and was tested under different scenarios to assess the
performance of the algorithm. The following sections describe these components and their corresponding results.
Computational experiments were conducted on a computer equipped with an Intel(R) Core(TM) i7-14650HX CPU
and 16 GB of RAM, running the Windows 11 operating system.
4.1  HRAGNN model experiments
Training data were obtained using an exact algorithm (EA) to derive an optimal allocation scheme for small-scale
graph data.  The dataset was designed to include scenarios with varying conditions, such as resource scarcity,
resource balance, and resource abundance. Specifically, for scenarios with four units of ResourceB, five units of
ResourceA, the numbers of tasks were set to two, three, four, five, six, seven, and eight, respectively, and 500
data samples were collected. This resulted in 3500 small-scale graph data samples and their corresponding optimal
allocation schemes.
To validate the effectiveness of the HRAGNN model, 80% of the dataset was used for training, whereas the
remaining 20% was used to evaluate model performance. The training performances of the different models were
compared using identical training parameters. The goal of training is to predict the importance of edges not included
in the allocation scheme as zero, whereas the edges included in the scheme are predicted with an importance value
of one. During the training process, downsampling was performed on the edge data within the graph to balance
the sample distribution, and the model was evaluated using the test set.
To ensure a comprehensive evaluation, HRAGNN was compared with multiple graph-based models, including
GCN, GAT, GraphSAGE, GIN, GTN, and GraphBERT. Additionally, an ablation study was conducted using
## HRAGNN
withoutalpha, a variant of HRAGNN that excludes probabilistic weighting, to assess the contribution
of this component. Furthermore, MLP, which is a model without GNN-based feature extraction, was included to
highlight the necessity of leveraging the graph structures for this task.
The hyperparameters used in the training process are listed in Table3.
The loss curves for different models during training are illustrated in Figures3(a) and (b), where Figure3(a)
r
epresents the training loss and Figure3(b) shows the validation loss.

Wang Q, et al.  Sci China Inf SciMay 2026, Vol. 69, Iss. 5, 152204:9
Figure 3(Color online) Loss curves for different models. (a) Training loss; (b) validation loss.
Table 4Model performance comparison. Bold indicates superior performance.
ModelAccuracyPrecisionRecallF1-scoreAUCTraining time (s)Inference time (s)
## HRAGNN0.84980.86640.82710.84630.9297186.88410.0063
## GCN0.79470.78070.81960.79970.8785187.75630.0070
## GAT0.79570.80020.78820.79420.8826197.80640.0085
GraphSAGE0.79820.77620.83800.80590.8799194.80570.0057
## GIN0.80000.79380.81050.80210.8855192.70420.0063
## GTN0.77490.72880.87570.79550.8590179.63940.0087
GraphBERT0.79760.79980.79390.79680.8834182.22510.0038
## MLP0.77170.76860.77750.77300.8545187.62050.0079
## HRAGNN
withoutalpha0.81040.79570.83540.81510.8965172.22340.0099
As illustrated in Figure3, the proposed HRAGNN model demonstrates exceptional performance in both training
and validation loss convergence. Compared with conventional models and the method proposed by Luo et al. [58],
HRAGNN achieves a faster convergence speed and lower loss values, indicating enhanced generalization capabilities.
Furthermore, ablation studies highlight the critical role of the probabilistic weighting mechanism—its removal results
in significant performance degradation. The MLP model also underperforms, highlighting the necessity for graph-
based feature extraction.
A set of widely used metrics for binary classification was employed to evaluate the classification performance of
each model comprehensively. The results are summarized in Table4.
## T
he results indicated that the proposed HRAGNN model outperformed all baseline methods across key classifica-
tion metrics. It achieved the highest accuracy, precision, F1-score, and AUC, demonstrating its strong discriminative
capability. In terms of computational efficiency, the training and inference times of HRAGNN remain competitive,
ensuring its practical applicability. The proposed HRAGNN model was motivated by GIN and GAT. In (3), a
learnable parameter is introduced to preserve the original central node information. An attention-based mechanism
is adopted to aggregate neighbor information. However, the attention coefficients are determined by matching the
probabilities and do not require explicit computation. This approach is based on the fact that the matching proba-
bility between resource allocation and a given task reflects the suitability of the resource for the task. Because the
objective of employing an attention mechanism is to precisely capture this suitability, directly using the matching
probability aligns more closely with practical requirements and expedites the inference process.
4.2  Algorithm evaluation
To comprehensively assess the performance of the HRAGNN-GCA under different scenarios, test instances were
designed on three scales: small (A= 5, B= 4), medium (A= 25, B= 20), and large (A= 60, B= 50). Each scale
was further subdivided into three scenarios: resource abundance (T=
## 3
## 4
B), resource balance (T=B), and high
task pressure (T=
## 5
## 4
B). For each scenario, 100 instances were established, and the average performance across
these 100 instances was used to evaluate the effectiveness of the algorithm. The details of the test scenarios are
presented in Table5.
To evaluate the performance of the HRAGNN-GCA algorithm comprehensively, four well-established algorithms
were selected for comparison: the EA, GA, PSO, knowledge-based constructive heuristic (KCH), and deep Q-
learning (DQN) [60]. The EA uses exhaustive search to solve small-scale problems and functions as a performance

Wang Q, et al.  Sci China Inf SciMay 2026, Vol. 69, Iss. 5, 152204:10
Table 5Example settings.
Example sizeIDExample descriptionABTNumber of examples
Small scale
1Resource abundant scenario543100
2Resource-task balanced scenario544100
3Task overload scenario545100
Medium scale
4Resource abundant scenario252015100
5Resource-task balanced scenario252020100
6Task overload scenario252025100
Large scale
7Resource abundant scenario605038100
8Resource-task balanced scenario605050100
9Task overload scenario605062100
Table 6Experimental results of the evaluation valueJ(mean±standard deviation). Bold indicates superior performance.
## IDEAPSOGAKCHDQNHRAGNN-GCA
## 10.6278±0.10690.6160±0.10790.6273±0.10710.6112±0.10840.6200±0.11000.6215±0.1102
## 20.5474±0.10260.5253±0.10440.5468±0.10250.5323±0.09990.5350±0.10300.5399±0.1035
## 30.5165±0.09230.4897±0.09350.5161±0.09260.5042±0.09580.5044±0.09550.5046±0.0954
## 4–0.6338±0.05050.8312±0.03020.8647±0.02730.8735±0.02600.8938±0.0248
## 5–0.5290±0.04350.7448±0.03800.8161±0.02620.8224±0.02810.8373±0.0280
## 6–0.4493±0.03870.6698±0.03840.7567±0.03590.7522±0.03820.7674±0.0388
## 7–0.5156±0.02920.8277±0.02060.9338±0.01330.9446±0.01200.9739±0.0063
## 8–0.4167±0.02620.7328±0.02540.9015±0.01420.9050±0.01380.9340±0.0112
## 9–0.3579±0.02200.6531±0.02410.8609±0.01460.8650±0.01420.8784±0.0138
Table 7Experimental results of the runtime (s). Bold indicates superior performance.
## IDEAPSOGAKCHDQNHRAGNN-GCA
## 10.1184±0.02581.1366±0.06840.9638±0.06170.0003±0.00051.1032±0.05080.4039±0.0308
## 20.3704±0.03151.0899±0.02120.9266±0.01090.0004±0.00051.1231±0.04150.4059±0.0279
## 30.9135±0.05591.1057±0.03240.9411±0.05960.0004±0.00051.0937±0.05130.4025±0.0289
## 4–3.2029±0.10251.9159±0.05780.0686±0.02802.8024±0.10340.6848±0.0226
## 5–3.1696±0.08981.8900±0.05300.0938±0.02902.8534±0.09240.6904±0.0227
## 6–3.1668±0.09961.8591±0.05090.1234±0.02942.9044±0.11270.6931±0.0248
## 7–7.2812±0.13246.9803±0.12383.2027±0.11804.5062±0.15171.0890±0.0709
## 8–7.2700±0.16336.9628±0.13464.2500±0.15114.6064±0.17481.0548±0.0484
## 9–7.4200±0.18167.0202±0.17025.3565±0.22384.7517±0.20241.0921±0.0512
benchmark for these instances.  However, owing to its unacceptable time complexity, it has only been used for
small-scale problem comparisons. The GA and PSO are commonly used global optimization algorithms, whereas
KCH is a heuristic based on marginal effects that can quickly generate good solutions.
The experimental results are summarized in Tables6–8.
Table6 presents the mean and standard deviation of the evaluation metricsfor each algorithm across different
scenarios, Table7 reports the runtime under the same conditions, and Table8 presents the results of the Wilcoxon
rank-sum test to assess statistical significance at the 5% level. As shown in Table6, HRAGNN-GCA exhibited
alower standard deviation in the evaluation metrics across multiple runs than the comparison algorithms. This
demonstrates that the method not only achieves superior average performance but also exhibits greater stability and
consistency, mitigating the performance fluctuations inherent in traditional heuristic algorithms caused by random
initialization or random operations. This characteristic is crucial for the credibility and practicality of the method
in real-world applications. As demonstrated by the time complexity analysis in Subsection 3.4, the computational
efficiency of our method primarily stems from its polynomial-time GNN inference and the overall framework, which
is dominated by a greedy allocation strategy.  The runtime data presented in Table7 for large-scale scenarios
e
mpirically corroborate this theoretical analysis, collectively validating the algorithm’s efficiency and scalability
when addressing large-scale randomized resource allocation problems.
The rapid decision-making capability of the solution method becomes particularly critical when addressing re-
source allocation problems with stringent real-time requirements.  The Wilcoxon rank-sum test results further
demonstrate that as the scenario scale expands, the advantage of HRAGNN-GCA over conventional methods be-

Wang Q, et al.  Sci China Inf SciMay 2026, Vol. 69, Iss. 5, 152204:11
Table 8Wilcoxon rank-sum test results for HRAGNN-GCA against other methods (p-value/significance).
## IDEAPSOGAKCHDQN
10.6583/No0.6823/No0.6725/No0.5357/No0.0123/No
20.5875/No0.2307/No0.6285/No0.5332/No0.0087/No
30.3731/No0.2764/No0.3904/No0.9688/No0.0054/No
4–0.0000/Yes3.8377e−27/Yes2.7865e−12/Yes1.2548e−05/Yes
5–0.0000/Yes1.3389e−29/Yes3.8766e−07/Yes9.8864e−06/Yes
6–0.0000/Yes1.1329e−29/Yes4.7800e−02/Yes7.6543e−05/Yes
7–0.0000/Yes0.0000/Yes0.0000/Yes0.0000/Yes
8–0.0000/Yes0.0000/Yes0.0000/Yes0.0000/Yes
9–0.0000/Yes0.0000/Yes7.0711e−14/Yes0.0000/Yes
Figure 4(Color online) Detailed experimental results in small-scale scenarios.  (a) System efficiency with varying resource quantities;
(b) runtime vs. system efficiency.
Figure 5(Color online) Detailed experimental results in medium-scale scenarios.  (a) System efficiency with varying resource quantities;
(b) runtime vs. system efficiency.
comes increasingly pronounced. Moreover, the statistical findings effectively rule out the possibility that the superior
performance observed on a small scale occurred by chance.
Figures4–6 present the detailed experimental results for each algorithm across different scenarios, covering small,
medium, and large scales. The graph on the left displays the average values of the evaluation function, where higher
values indicate better performance. The right scatter plot illustrates the relationship between runtime and the
evaluation value; specifically, points closer to the upper-left corner represent superior efficiency and performance.
To compare the results of the algorithms visually, the performance evaluation values and efficiencies across
different scenarios are illustrated in Figure7.
## T
he observations reveal that, in small-scale instances, the GA results are very close to the optimal solution
obtained by the EA, followed by the HRAGNN-GCA algorithm. However, in terms of computation time, the KCH
algorithm outperformed the other algorithms.
In medium- and large-scale instances, the HRAGNN-GCA algorithm gradually showed its advantages, consistently
achieving the best outcomes. While KCH maintained the fastest solution speed in medium-scale instances, as the
problem size increased, HRAGNN-GCA surpassed it in terms of both solution quality and speed. The advantages
of the GNN-GCA algorithm became more pronounced as the scale increased.
The superior performance of HRAGNN-GCA in large-scale instances may be attributed to the network’s ability

Wang Q, et al.  Sci China Inf SciMay 2026, Vol. 69, Iss. 5, 152204:12
Figure 6(Color online) Detailed experimental results in large-scale scenarios.  (a) System efficiency with varying resource quantities;
(b) runtime vs. system efficiency.
Figure 7(Color online) Comparison of algorithm performance across scenarios.
to learn an appropriate method for reconstructing edges, allowing the results to reach relatively high levels. In
addition, its parallel processing capability and rapid construction enable the algorithm to achieve the best runtime
for large-scale instances. In contrast, traditional search algorithms, such as GA and PSO, experience performance
degradation as the problem scale increases. As the problem size increases, the DQN algorithm requires exponentially
increasing resources, resulting in low computational efficiency.
After training on small-scale samples encompassing diverse scenarios, HRAGNN-GCA demonstrated robust gen-
eralization capabilities for large-scale scenarios far exceeding the scope of the training data while maintaining
exceptional resource allocation performance. Compared to traditional optimization algorithms (such as metaheuris-
tics), the proposed approach exhibits significant advantages in scalability and practical applicability. Conventional
methods often experience high computational complexity or convergence difficulties in large-scale problems, whereas
our model achieves efficient inference owing to its generalization capability. This characteristic substantially en-
hances the adaptability and practical utility of the method for real-world large-scale stochastic resource allocation
systems.
## 5  Conclusion
This study modeled a heterogeneous stochastic resource allocation problem and demonstrated the effectiveness of a
GNN-based approach in solving it. The proposed HRAGNN-GCA method shows notable improvements in solution
quality and computational efficiency compared with existing heuristic-based methods. It can be trained on small-
scale instances and applied to large-scale instances. The experimental results confirm the competitive performance
of this approach, particularly in large-scale scenarios involving complex resource-task relationships.
This method is broadly applicable to various resource allocation tasks under uncertainty, such as task scheduling,

Wang Q, et al.  Sci China Inf SciMay 2026, Vol. 69, Iss. 5, 152204:13
energy management, and network resource optimization, where resource heterogeneity and probabilistic constraints
must be considered.
Future research will focus on further optimizing the GNN architecture and exploring alternative neural network
structures to enhance the solution quality in more complex and dynamic environments. Additionally, the integration
of intelligent algorithms, such as reinforcement learning and metaheuristics, will be explored to further improve the
allocation performance and adaptability.
AcknowledgementsThis work was supported in part by Beijing Natural Science Foundation (Grant No. 4252050), National Science Fund
for Distinguished Young Scholars (Grant No. 62425304), and Basic Science Center Programs of National Natural Science Foundation of China
(Grant No. 62088101).
## References
1  Castanon D A, Wohletz J M. Model predictive control for stochastic resource allocation.IEEE Trans Automat Contr, 2009, 54: 1739–1750
## 2
Wang Y, Xin B, Chen J. An adaptive memetic algorithm for the joint allocation of heterogeneous stochastic resources.IEEE Trans
## C
ybern, 2021, 52: 11526–11538
3Li J, Xin B, Pardalos P M, et al. Solving bi-objective uncertain stochastic resource allocation problems by the CVaR-based risk measure
and decomposition-based multi-objective evolutionary algorithms.Ann Oper Res, 2021, 296: 639–666
4Xu Y, Gui G, Gacanin H, et al. A survey on resource allocation for 5G heterogeneous networks: current research, future trends, and
challenges.IEEE Commun Surv Tutorials, 2021, 23: 668–695
## 5
Aatabe M, Abbadi R E, Vargas A N, et al. Stochastic energy management strategy for autonomous PV-microgrid under unpredictable
load consumption.IEEE Access, 2024, 12: 84401–84419
## 6
Li C, Grossmann I E. A review of stochastic programming methods for optimization of process systems under uncertainty.Front Chem
## E
ng , 2021, 2: 622241
## 7
Chen Y, Xu J, Wu Y, et al. Dynamic task offloading and resource allocation for NOMA-aided mobile edge computing: an energy efficient
design.IEEE Trans Serv Comput, 2024, 17: 1492–1503
8Huang J, Lv B, Wu Y, et al. Dynamic admission control and resource allocation for mobile edge computing enabled small cell network.
IEEE Trans Veh Technol, 2022, 71: 1964–1973
## 9
Cebrowski A K, Garstka J J. Network-centric warfare: its origin and future. In: Proceedings of US Naval Institute Proceedings, 1998.
## 124: 28–35
10  Paradis S, Benaskeur A, Oxenham M, et al. Threat evaluation and weapons allocation in network-centric warfare. In: Proceedings of
2005 7th International Conference on Information Fusion, 2005
11  Cheng Q, Chen D R, Gong J L. Weapon-target assignment of ballistic missiles based on Q-learning and genetic algorithm. In: Proceedings
of 2021 IEEE International Conference on Unmanned Systems (ICUS), 2021. 908–912
12  Ruining L, Yan Z. Improved genetic algorithm for weapon target assignment problem. In: Proceedings of 2021 International Symposium
on Computer Technology and Information Science (ISCTIS), 2021. 19–23
13  Huang J, Li X, Yang Z, et al. A novel elitism co-evolutionary algorithm for antagonistic weapon-target assignment.IEEE Access, 2021,
## 9
## : 139668
14  Kong L, Wang J, Zhao P. Solving the dynamic weapon target assignment problem by an improved multiobjective particle swarm opti-
mization algorithm.Appl Sci, 2021, 11: 9254
## 1
5  Zhai H R, Wang W H, Li Q Z, et al. Weapon-target assignment based on improved PSO algorithm. In: Proceedings of 2021 33rd Chinese
Control and Decision Conference (CCDC), 2021. 6320–6325
16  Xu Q Q, Li K Q, Yue Z Q, et al. Weapon target allocation based on GA-APSO algorithm.IEEE Access, 2024, 12: 164337
## 1
7  Fang F, He J F, Li Q W, et al. Weapon-target assignment based on improved particle swarm optimization for different allocation criteria.
In: Proceedings of 2021 China Automation Congress (CAC), 2021. 6628–6633
18  Zhang J, Kong M, Zhang G, et al. Weapon-target assignment using a whale optimization algorithm.Int J Comput Intell Syst, 2023, 16:
## 6
## 2
19  Xin B, Chen J, Zhang J, et al. Efficient decision makings for dynamic weapon-target assignment by virtual permutation and tabu search
heuristics.IEEE Trans Syst Man Cybern C, 2010, 40: 649–662
## 2
0  Xin B, Chen J, Peng Z, et al. An efficient rule-based constructive heuristic to solve dynamic weapon-target assignment problem.IEEE
## Trans Syst Man Cybern A, 2010, 41: 598–606
## 2
1  Yi X, Yu H, Xu T. Solving multi-objective weapon-target assignment considering reliability by improved MOEA/D-AM2M.
## Neurocomputing, 2024, 563: 126906
22  Wu X, Chen C, Ding S. A modified MOEA/D algorithm for solving bi-objective multi-stage weapon-target assignment problem.IEEE
## A
ccess, 2021, 9: 71832–71848
23  Li S, He X, Xu X, et al. Weapon-target assignment strategy in joint combat decision-making based on multi-head deep reinforcement
learning.IEEE Access, 2023, 11: 113740
## 2
4  Wang X, Zhang Y, Wang G. Target assignment for multiple stages of weapons systems using a deep Q-learning network and a modified
artificial bee colony method.Comput Electrical Eng, 2024, 118: 109378
25  Ahuja R K, Kumar A, Jha K C, et al. Exact and heuristic algorithms for the weapon-target assignment problem.Operations Res, 2007,
## 55: 1136–1146
26  Bogdanowicz Z R, Coleman N P. Sensor-target and weapon-target pairings based on auction algorithm. In: Proceedings of the 11th
WSEAS International Conference on Applied Mathematics, 2007. 92–96
27  Cao Z Q, Zhang Y J, Li Y, et al. Solving the dynamic sensor/weapon-target assignment problem by generation strategy optimization.
In: Proceedings of 2021 5th Chinese Conference on Swarm Intelligence and Cooperative Control, 2022. 546–555
28  Li G, He G, Zheng M, et al. Uncertain sensor-weapon-target allocation problem based on uncertainty theory.Symmetry, 2023, 15: 176
## 2
9  Xin B, Wang Y, Chen J. An efficient marginal-return-based constructive heuristic to solve the sensor-weapon-target assignment problem.
IEEE Trans Syst Man Cybern Syst, 2018, 49: 2536–2547
30  Li C, Xin B, He Y M, et al. Dynamic weapon target assignment based on deep Q network. In: Proceedings of 2023 42nd Chinese Control
Conference (CCC), 2023. 1773–1778
31  Hu T, Zhang X, Luo X, et al. Dynamic target assignment by unmanned surface vehicles based on reinforcement learning.Mathematics,
## 2
## 024, 12: 2557
32  Wang L J, Li J X, Wang G. Piecewise linearization and neighborhood-structure-based heuristic for the sensor-weapon-target assignment
problem. In: Proceedings of 2024 China Automation Congress (CAC), 2024. 504–509
33  Wang Y P, Xin B, Chen J. Modeling and optimization of multi-stage sensor-weapon-target assignment. Control Theory Appl, 2019, 36:
## 1886–1895
34  Xia F, Sun K, Yu S, et al. Graph learning: a survey.IEEE Trans Artif Intell, 2021, 2: 109–127
## 3
5  Cappart Q, Chetelat D, Khalil E B, et al. Combinatorial optimization and reasoning with graph neural networks. J Mach Learn Res,
## 2023, 24: 1–61

Wang Q, et al.  Sci China Inf SciMay 2026, Vol. 69, Iss. 5, 152204:14
36  Zhang S, Tong H, Xu J, et al. Graph convolutional networks: a comprehensive review.Comput Soc Netw, 2019, 6: 1–23
37  Velickovic P, Cucurull G, Casanova A, et al. Graph attention networks. In: Proceedings of ICLR, 2017
38  Hamilton W, Ying Z T, Leskovec J. Inductive representation learning on large graphs. In: Proceedings of Adv. Neural Inf. Process., 2017
39  Chen C, Li K, Teo S G, et al. Gated residual recurrent graph neural networks for traffic prediction.AAAI, 2019, 33: 485–492
## 4
0  Jiang W, Luo J. Graph neural network for traffic forecasting: a survey.Expert Syst Appl, 2022, 207: 117921
41  Li Y, Qian B, Zhang X, et al. Graph neural network-based diagnosis prediction.Big Data, 2020, 8: 379–390
42  Zhang X M, Liang L, Liu L, et al. Graph neural networks and their current applications in bioinformatics.Front Genet, 2021, 12: 690049
## 4
3  Wu S W, Sun F, Zhang W T, et al. Graph neural networks in recommender systems: a survey. ACM Comput Surv, 2022, 55: 1–37
44  Gao C, Zheng Y, Li N, et al. A survey of graph neural networks for recommender systems: challenges, methods, and directions.ACM
## Trans Recomm Syst, 2023, 1: 1–51
45  Fan W Q, Ma Y, Li Q, et al. Graph neural networks for social recommendation. In: Proceedings of the World Wide Web Conference,
## 2019. 417–426
46  Fan W, Ma Y, Li Q, et al. A graph neural network framework for social recommendations.IEEE Trans Knowl Data Eng, 2020, 34:
## 2
## 033–2047
47  Khalil E, Dai H J, Zhang Y Y, et al. Learning combinatorial optimization algorithms over graphs. In: Proceedings of Adv. Neural Inf.
## Process. Syst, 2017
48  Gasse M, Ch ́etelat D, Ferroni N, et al. Exact combinatorial optimization with graph convolutional neural networks. In: Proceedings of
## Adv. Neural Inf. Process. Syst, 2019
49  Pham T, Tran T, Phung D, et al. Column networks for collective classification. In: Proceedings of AAAI, 2017. 31: 2485-2491
50  Peng Y, Guo J, Yang C. Learning resource allocation policy: vertex-GNN or edge-GNN?Trans Mach Learn Comm Netw, 2024, 2: 190–209
## 5
1  Wang Q, Wang Y J, Xin B, et al. Dynamic weapon-target assignment optimization integrating deep reinforcement learning and graph
neural networks. Control Theory & Appl, 2025, doi: 10.7641/CTA.2025.50065
52  Li Y, Zhang X, Zeng T, et al. Task placement and resource allocation for edge machine learning: a GNN-based multi-agent reinforcement
learning paradigm.IEEE Trans Parallel Distrib Syst, 2023, 34: 3073–3089
## 5
3  Meng C, Tang M, Setayesh M, et al. Tackling resource allocation for decentralized federated learning: a GNN-based approach.IEEE
## T
rans Mobile Comput, 2025, 24: 9554–9569
## 5
4  Luo Z, Bao Y, Wu C. Optimizing task placement and online scheduling for distributed GNN training acceleration in heterogeneous
systems.IEEE ACM Trans Netwing, 2024, 32: 3715–3729
## 5
5  Hao X, She C, Lep Yeoh P, et al. Hybrid-task meta-learning: a GNN approach for scalable and transferable bandwidth allocation.IEEE
## T
rans Wireless Commun, 2024, 23: 19820–19835
56  Ma Z Y, Xiong J, Gong H J, et al. Adaptive depth graph neural network-based dynamic task allocation for UAV-UGVs under complex
environments. IEEE Trans Intell Veh, 2025, 10: 3573–3586
57  Wang J G, Xin B, Li G C. Combinatorial design of fast constructional algorithms for joint allocation off fire power and guidance resources.
## Sci Sin Inform, 2024, 54: 1458–1473
58  Luo J, Fei Z, Wang X, et al. GNN-based resource allocation for digital twin-enhanced multi-UAV radar networks.IEEE Wireless Commun
## L
ett  , 2024, 13: 3137–3141
## 5
9  Bogdanowicz Z R. A new efficient algorithm for optimal assignment of smart weapons to targets.  Comput & Math Appl, 2009, 58:
## 1965–1969
60  Li C, Xin B, Wang D J, et al. Dynamic weapon target assignment based on deep Q network. In: Proceedings of 2023 42nd Chinese
Control Conference (CCC), 2023. 1773–1778