---
layout: post
title: "Links for December 2026"
date: 2026-12-14
mathjax: true
description: "December 2026 links: Alex Damian's MIT course on deep learning theory, Eshaan Nichani on multi-index models and feature learning, William Thurston on proof and progress in mathematics, Physics and Prompts, 3Blue1Brown on the Riemann hypothesis, non-Euclidean gradient descent at the edge of stability, AI In Context on Joseph Rotblat, Distill on t-SNE, score-based generative modeling through SDEs, and Vitalik Buterin contra Scott Alexander on SURA."
keywords: Alex Damian, deep learning theory, MIT 18.S995, Eshaan Nichani, multi-index models, feature learning, kernel methods, central flows, William Thurston, proof and progress in mathematics, Jaffe and Quinn, Terry Tao, Physics and Prompts, Proofs and Prompts, 3Blue1Brown, Grant Sanderson, Riemann hypothesis, Levent Alpöge, Lean, zeta function, edge of stability, non-Euclidean gradient descent, sharpness, dual norms, Ising model, AI In Context, Joseph Rotblat, Manhattan Project, Richard Feynman, Distill, t-SNE, diffusion models, score-based generative modeling, stochastic differential equations, probability flow ODE, Vitalik Buterin, Scott Alexander, SURA, AI safety
---
**1:** [Alex Damian's course on deep learning theory](https://alex-damian.github.io/18-s995/).

Alex Damian is an Assistant Professor at MIT whose research focuses on the mathematical foundations of deep learning. This past semester, he taught a course on deep learning theory covering topics such as scaling limits, feature learning, and optimization. He posted a syllabus and accompanying lecture notes for the course on the class webpage, providing a nice resource for those wanting to learn the basics of deep learning theory.

What I find fairly unique about Damian as a researcher is his ability to do both rigorous mathematics-style research (such as his work on [multi-index models](https://arxiv.org/abs/2506.05500)) and less rigorous physics-style research, such as the approach he took in his paper introducing [central flows](https://arxiv.org/abs/2410.24206) (co-led with Jeremy Cohen).

This ability to usefully adopt both styles appears in these lecture notes as well. For example, in [his notes on optimization](https://alex-damian.github.io/18-s995/notes/optimization.pdf), he shows how dimensional analysis can be a powerful source of intuition for understanding optimization dynamics.

One of the standout lecture notes is [the one on feature learning](https://alex-damian.github.io/18-s995/notes/feature-learning.pdf). The notes explain why, in the setting of single- and multi-index models, gradient descent with feature learning can outperform kernel methods, showcasing the power of feature learning.

**2:** [Eshaan Nichani on feature learning and multi-index models](https://learningmechanics.pub/multi-index-feature-learning/).

[Eshaan Nichani](https://eshaannichani.com/) is a postdoc at Microsoft Research NYC. He is also a close collaborator of Alex Damian, including on papers such as [self-stabilization at the edge of stability](https://arxiv.org/abs/2209.15594) (where the two were co-first authors) and [non-linear feature learning with three-layer neural networks](https://arxiv.org/abs/2305.06986).

In this blog post, [hosted on the](https://x.com/EshaanNichani/status/2131470002372915397) [Learning Mechanics website](https://learningmechanics.pub/), he gives a tutorial on multi-index models and feature learning. To recap, a multi-index model is a function that is the composition of (1) a projection to a lower-dimensional space and (2) a nonlinearity via a link function:

$$f^\ast(x) = g(Ux)$$

Multi-index models are meant to be minimal models that capture the fact that real-world target functions are often both nonlinear and dependent on low-dimensional structure. Not only is this blog post a strong introduction to multi-index models, but it also features a really nice recap of feature learning in general.

**3:** [Bill Thurston on proof and progress in mathematics](https://arxiv.org/abs/math/9404236).

Bill Thurston was a famous mathematician who won the Fields Medal and made seminal contributions to low-dimensional topology. He wrote this essay partially as a critical response to [Jaffe and Quinn](https://arxiv.org/abs/math/9307227)'s proposal of "theoretical mathematics", but also to offer his own meditations on what the essential core of mathematics is. The essay has been [praised by people like Terry Tao](https://terrytao.wordpress.com/2012/08/22/bill-thurston/) for its detailed description of the nuances of mathematical thinking.

Thurston critiques Jaffe and Quinn's taxonomy of mathematics---which ranges from speculative to rigorous---as one-dimensional. He argues that they ignored the many, many different things that go into being a mathematician.

He points out the difficulty in even *defining* mathematics (to the satisfaction of, say, a mathematician). One could attempt definitions like "mathematicians study abstract relations", but these types of definitions leave a lot to be desired. Instead, he offers this recursive definition, which simultaneously defines both mathematics and mathematicians:

> - Mathematics includes the natural numbers and plane and solid geometry.
> - Mathematics is that which mathematicians study.
> - Mathematicians are those humans who advance human understanding of mathematics.

Here's my loose understanding of his definition:

Stuff like prime numbers and classical Euclidean geometry are *obviously* mathematics. So someone who studies these things can properly be considered a mathematician. But one will soon notice that the type of people who study prime numbers will disproportionately be studying other things as well---for example, they might also be interested in complex analysis. And this doesn't seem superficial, because analysis shares a similar, if hard-to-describe, spirit with the study of prime numbers. So we can say that analysis is also a part of mathematics.

I want to highlight the last part of the definition: that a mathematician advances human *understanding*. This choice is deliberate on Thurston's part, as he specifically wanted to highlight that mathematics is *not* just about proving theorems (an observation that has proved prescient).

He also highlights the importance of social motivations in why people do mathematics. It might be tempting to toss such considerations aside and say that mathematicians should simply be above desires for things as unseemly as prestige and recognition. But this is not reality. It's perfectly natural that mathematicians are motivated by such things---so a useful notion of a mathematician should leave room for them. 

**4:** [Physics and Prompts](https://physicsandprompts.com/).

This is a new website for physicists to discuss, in an open-forum setting, their thoughts on the impact of AI on physics. It's inspired by its math analogue, [Proofs and Prompts](https://proofsandprompts.com/).

While the impact of AI on physics has so far been less dramatic than it has been for math, this will likely soon change. It seems like a good idea to have a dedicated public space for the field to work out how to adapt to changes due to AI in real time.

**5:** [3Blue1Brown on the Riemann hypothesis](https://www.youtube.com/watch?v=zqzk43bSdDI).

As most people reading this blog have probably heard, the Riemann hypothesis, until then the most famous open problem in all of mathematics, was [proven](https://alpo.ge/remark.pdf) by Anthropic staff mathematician Levent Alpöge with generous help from Claude. Before then, it had already been clear that math would never be the same, but this proof somehow felt definitive. If even *the Riemann hypothesis* can be taken out, then in this new world we live in, truly nothing is sacred.

The Riemann hypothesis was first proposed in a paper by the famous mathematician Bernhard Riemann. Since then, the Riemann hypothesis has been a truly tremendous guiding force in the development of mathematics. It was included as one of Hilbert's famous twenty-three problems. And it was also included as one of the seven Millennium Prize Problems. (It's the only problem to be both a Hilbert problem and a Millennium Prize Problem.)

Presciently, Grant Sanderson (the creator of the 3Blue1Brown YouTube channel) had spent the past year and a half asking mathematicians what their reactions would be to a Lean-verified proof of the hypothesis. It's fascinating to watch their responses. It's clear that, for many of the mathematicians, even *contemplating* the idea of a Lean-verified proof of the Riemann hypothesis provoked an amused disbelief. 

On balance, I was very impressed by the answers they gave. Despite being asked a pretty out-there question, they were admirably calibrated---though one has to account for the fact that these are mathematicians whom Sanderson himself chose to ask, and perhaps the editing chose the most flattering quotes to include in the video.

<div style="position: relative; padding-bottom: 56.25%; height: 0; overflow: hidden; max-width: 100%;">
    <iframe
        style="position: absolute; top: 0; left: 0; width: 100%; height: 100%;"
        src="https://www.youtube.com/embed/zqzk43bSdDI"
        title="YouTube video player"
        frameborder="0"
        allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
        allowfullscreen>
    </iframe>
</div>

**6:** [Islamov, Crawshaw, Cohen, and Gower on non-Euclidean gradient descent at the edge of stability](https://arxiv.org/abs/2603.05002).

I enjoyed this paper on the edge of stability with non-Euclidean gradient descent---which is gradient descent when working in norms other than the $\ell_2$ norm (also known as the Euclidean norm).

The paper does a nice job of explaining the basics of descent under different norms, and why things become more complicated in the non-Euclidean setting. In Euclidean space, we don't have to keep careful track of the difference between vectors and covectors, since the norms for vectors and covectors are both the $\ell_2$ norm. But with other norms, they differ. For example, for the $\ell_\infty$ norm, the dual norm is the $\ell_1$ norm. Similarly, for matrices, the spectral norm is the dual norm to the nuclear norm.

It turns out that, just like how the notion of the norm of the gradient changes, so does the correct notion of the sharpness. With the Euclidean norm, the sharpness is given by the following optimization problem:

$$S = \max_{\|d\|_2 = 1} d^T H d$$

This returns precisely the largest eigenvalue of the Hessian $H$.

We can then define a generalized sharpness in other norms by just replacing the $\ell_2$ norm in the above criterion. However, the catch is that the new notion of sharpness is NP-hard to compute in general. For example, consider an Ising model with binary spins $\sigma_i \in \lbrace -1, 1 \rbrace$. If you let the matrix $H$ be the negative Hamiltonian, and let the norm be the $\ell_\infty$ norm, then the "sharpness" is precisely the negative of the ground-state energy.

**7:** [AI In Context on Joseph Rotblat](https://www.youtube.com/watch?v=NzBelP6Srgo).

This new video from AI In Context tells the story of Joseph Rotblat, the only physicist to quit the Manhattan Project on grounds of conscience. He was later awarded the Nobel Peace Prize for his work toward nuclear disarmament. 

It's interesting to model the psychology that allows one to quit in this circumstance. It doesn't seem to have been a difference in intellectual understanding. Many of the physicists expressed concern about the world in the post-nuclear age, including the usually more upbeat Richard Feynman, who provided this quote:

> I returned to civilization shortly after that and went to Cornell to teach, and my first impression was a very strange one. I can't understand it any more, but I felt very strongly then. I sat in a restaurant in New York, for example, and I looked out at the buildings and I began to think, you know, about how much the radius of the Hiroshima bomb damage was and so forth... How far from here was 34th street?... All those buildings, all smashed — and so on. And I would go along and I would see people building a bridge, or they'd be making a new road, and I thought, they're *crazy*, they just don't understand, they don't *understand*. Why are they making new things? It's so useless.
>
> But, fortunately, it's been useless for almost forty years now, hasn't it? So I've been wrong about it being useless making bridges and I'm glad those other people had the sense to go ahead.

So what was different about Rotblat? In some sense, we'll never know. But if I had to guess, the main difference was not intellectual but the possession of a specific type of courage: to not conform, to not be content with "well, it's inevitable" or "everyone else is doing it".

<div style="position: relative; padding-bottom: 56.25%; height: 0; overflow: hidden; max-width: 100%;">
    <iframe
        style="position: absolute; top: 0; left: 0; width: 100%; height: 100%;"
        src="https://www.youtube.com/embed/NzBelP6Srgo"
        title="YouTube video player"
        frameborder="0"
        allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
        allowfullscreen>
    </iframe>
</div>

**8:** [Wattenberg, Viégas, and Johnson on how to use t-SNE effectively](https://distill.pub/2016/misread-tsne/).

This is from Distill, an online journal. It hasn't been updated since 2021, but it still has a nice backlog of explainers for foundational concepts in machine learning.

Here they explain t-SNE (t-distributed stochastic neighbor embedding), an example of a nonlinear dimensionality reduction method---as opposed to principal component analysis, which wants to find the linear structure of the data. The way t-SNE works is that, given data in a high-dimensional space, it maps it to a lower-dimensional space (most commonly two dimensions, sometimes three) in such a way that local structure is preserved, but not necessarily global structure. This allows t-SNE to identify clusters in the data, though the relationship between the clusters is not necessarily accurate.

**9:** [Song et al. on score-based generative modeling through SDEs](https://arxiv.org/abs/2011.13456).

This is a paper from 2021, back when diffusion models were first starting to become more popular. I marvel at the number of important foundational ideas that were introduced in this paper. The main body is nine pages long, and over that span it manages to:

* Introduce the continuous-time SDE formulation of diffusion models, where noising is the forward SDE and sampling is the reverse-time SDE. Before then, the usual perspective used the language of discrete-time Markov chains.
* By connecting to SDEs, also elucidate the link between diffusion models and Langevin sampling.
* Coin the terms Variance Exploding SDE and Variance Preserving SDE, to distinguish the two most common types of noising process at the time (Variance Exploding refers to Brownian motion noising, whereas Variance Preserving corresponds to an Ornstein-Uhlenbeck process).
* Introduce predictor-corrector samplers into diffusion models.
* Introduce probability flow ODEs.

I feel like if one person had invented all of these things, spread out over several years, that would be a notably productive stretch. This many core ideas being present in one paper is ridiculous.

**10:** [Vitalik Buterin contra Scott Alexander on SURA](https://vitalik.eth.limo/general/2026/11/28/contra_scott_on_sura.html).

The AI safety community has become increasingly split along various axes, one of them being how good of an idea a hard pause on AI development is. Scott Alexander recently wrote [a long post on LessWrong](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura) arguing against a position he called SURA (which stands for "Stop Unilaterally + Raise Awareness"). At the risk of oversimplifying, the main thrust of his claim is that SURA completely jettisons any hope of the good future worlds in which alignment-conscious companies use their lead to properly align superintelligence (by doing alignment research with very advanced, near-superintelligent AIs).

Scott's post has inspired much debate, including responses from [Geoffrey Irving](https://www.lesswrong.com/posts/enzpS72uDmomiWN7a/against-strawmanning-unilateral-pauses) and [Zvi Mowshowitz](https://thezvi.substack.com/p/scott-alexanders-against-sura-seems). Perhaps more surprisingly, Vitalik Buterin, the creator of the popular cryptocurrency Ethereum, has also decided to weigh in, arguing against Scott's position.

While Vitalik's post is long, one part I thought was interesting to highlight is the dichotomy of what he called small-coalition versus large-coalition mentality. As Vitalik pointed out, if you look at Scott Alexander's work during what many consider his peak (roughly 2013-2017), common recurring themes are [tribalism](https://slatestarcodex.com/2014/09/30/i-can-tolerate-anything-except-the-outgroup/) and productive versus unproductive ways to resolve political conflict. Scott's writing can be broadly interpreted as advocating for a large-coalition mentality.

However, the position that Scott currently advocates for seems to be firmly small-coalition. It is advocating for concentrating an extremely large amount of power in a small group of people (leading AI companies, but also Bay Area rationalists and effective altruists more broadly). History suggests that this is rarely a good idea.
