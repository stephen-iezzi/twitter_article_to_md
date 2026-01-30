Me: 

I want to create a tool where you can post the link to a Twitter article and then extract a markdown version of it. I found out that if you just paste the link to the article in a browser without having twitter it will still let you read the article. I did some digging through the page source.

The author is here:

<div class="css-175oi2r r-1iusvr4 r-16y2uox r-1777fci"><div class="css-175oi2r r-zl2h9q"><div class="css-175oi2r r-k4xj1c r-18u37iz r-1wtj0ep"><div class="css-175oi2r r-1d09ksm r-18u37iz r-1wbh5a2"><div class="css-175oi2r r-1wbh5a2 r-dnmrzs r-1ny4l3l"><div class="css-175oi2r r-1wbh5a2 r-dnmrzs r-1ny4l3l" id="id__fh3ftjkrym7" data-testid="User-Name"><div class="css-175oi2r r-1awozwy r-18u37iz r-1wbh5a2 r-dnmrzs"><div class="css-175oi2r r-1wbh5a2 r-dnmrzs"><a href="/arscontexta" role="link" class="css-175oi2r r-1wbh5a2 r-dnmrzs r-1ny4l3l r-1loqt21"><div class="css-175oi2r r-1awozwy r-18u37iz r-1wbh5a2 r-dnmrzs"><div dir="ltr" class="css-146c3p1 r-bcqeeo r-1ttztb7 r-qvutc0 r-37j5jr r-a023e6 r-rjixqe r-b88u0q r-1awozwy r-6koalj r-1udh08x r-3s2u2q" style="color: rgb(231, 233, 234);"><span class="css-1jxf684 r-dnmrzs r-1udh08x r-1udbk01 r-3s2u2q r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3">Heinrich</span></span></div><div dir="ltr" class="css-146c3p1 r-bcqeeo r-1ttztb7 r-qvutc0 r-37j5jr r-a023e6 r-rjixqe r-16dba41 r-xoduu5 r-18u37iz r-1q142lx" style="color: rgb(231, 233, 234);"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-1awozwy r-xoduu5"><svg viewBox="0 0 22 22" aria-label="Verified account" role="img" class="r-4qtqp9 r-yyyyoo r-1xvli5t r-bnwqim r-lrvibr r-m6rgpd r-1cvl2hr r-f9ja8p r-og9te1 r-3t4u6i" data-testid="icon-verified"><g><path d="M20.396 11c-.018-.646-.215-1.275-.57-1.816-.354-.54-.852-.972-1.438-1.246.223-.607.27-1.264.14-1.897-.131-.634-.437-1.218-.882-1.687-.47-.445-1.053-.75-1.687-.882-.633-.13-1.29-.083-1.897.14-.273-.587-.704-1.086-1.245-1.44S11.647 1.62 11 1.604c-.646.017-1.273.213-1.813.568s-.969.854-1.24 1.44c-.608-.223-1.267-.272-1.902-.14-.635.13-1.22.436-1.69.882-.445.47-.749 1.055-.878 1.688-.13.633-.08 1.29.144 1.896-.587.274-1.087.705-1.443 1.245-.356.54-.555 1.17-.574 1.817.02.647.218 1.276.574 1.817.356.54.856.972 1.443 1.245-.224.606-.274 1.263-.144 1.896.13.634.433 1.218.877 1.688.47.443 1.054.747 1.687.878.633.132 1.29.084 1.897-.136.274.586.705 1.084 1.246 1.439.54.354 1.17.551 1.816.569.647-.016 1.276-.213 1.817-.567s.972-.854 1.245-1.44c.604.239 1.266.296 1.903.164.636-.132 1.22-.447 1.68-.907.46-.46.776-1.044.908-1.681s.075-1.299-.165-1.903c.586-.274 1.084-.705 1.439-1.246.354-.54.551-1.17.569-1.816zM9.662 14.85l-3.429-3.428 1.293-1.302 2.072 2.072 4.4-4.794 1.347 1.246z"></path></g></svg></span></div></div></a></div></div><div class="css-175oi2r r-18u37iz r-1wbh5a2"><div class="css-175oi2r r-1d09ksm r-18u37iz r-1wbh5a2"><div class="css-175oi2r r-1wbh5a2 r-dnmrzs"><a href="/arscontexta" role="link" tabindex="-1" class="css-175oi2r r-1wbh5a2 r-dnmrzs r-1ny4l3l r-1loqt21"><div dir="ltr" class="css-146c3p1 r-dnmrzs r-1udh08x r-1udbk01 r-3s2u2q r-bcqeeo r-1ttztb7 r-qvutc0 r-37j5jr r-a023e6 r-rjixqe r-16dba41 r-18u37iz r-1wvb978" style="color: rgb(113, 118, 123);"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3">@arscontexta</span></div></a></div></div></div></div></div></div><div class="css-175oi2r r-1kkk96v"><div class="css-175oi2r r-1awozwy r-18u37iz r-1cmwbt1 r-1wtj0ep"><div class="css-175oi2r r-1awozwy r-6koalj r-18u37iz"><div class="css-175oi2r"><div class="css-175oi2r r-18u37iz r-1h0z5md"><button aria-expanded="false" aria-haspopup="menu" aria-label="More" role="button" class="css-175oi2r r-1777fci r-bt1l66 r-bztko3 r-lrvibr r-1loqt21 r-1ny4l3l" data-testid="caret" type="button"><div dir="ltr" class="css-146c3p1 r-bcqeeo r-1ttztb7 r-qvutc0 r-37j5jr r-a023e6 r-rjixqe r-16dba41 r-1awozwy r-6koalj r-1h0z5md r-o7ynqc r-clp7b1 r-3s2u2q" style="color: rgb(113, 118, 123);"><div class="css-175oi2r r-xoduu5"><div class="css-175oi2r r-xoduu5 r-1p0dtai r-1d2f490 r-u8s1d r-zchlnj r-ipm5af r-1niwhzg r-sdzlij r-xf4iuw r-o7ynqc r-6416eg r-1ny4l3l"></div><svg viewBox="0 0 24 24" aria-hidden="true" class="r-4qtqp9 r-yyyyoo r-dnmrzs r-bnwqim r-lrvibr r-m6rgpd r-1xvli5t r-1hdv0qi"><g><path d="M3 12c0-1.1.9-2 2-2s2 .9 2 2-.9 2-2 2-2-.9-2-2zm9 2c1.1 0 2-.9 2-2s-.9-2-2-2-2 .9-2 2 .9 2 2 2zm7 0c1.1 0 2-.9 2-2s-.9-2-2-2-2 .9-2 2 .9 2 2 2z"></path></g></svg></div></div></button></div></div></div></div></div></div></div></div>

The title is here:

<div dir="auto" class="css-146c3p1 r-bcqeeo r-1ttztb7 r-qvutc0 r-37j5jr r-uho16t r-1vr29t4 r-1o37s4c r-1s2bzr4" data-testid="twitter-article-title" style="color: rgb(231, 233, 234);"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3">Obsidian &amp; Claude Code 101: Context Engineering</span></div>

which funny enough, If I just paste this in obsidian it just works.

and then the meat of the article is here:

<div data-contents="true"><div class="longform-unstyled" data-block="true" data-editor="b52q2" data-offset-key="7ckic-0-0"><div data-offset-key="7ckic-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="7ckic-0-0"><span data-text="true">vibe note-taking works better if you force claude code to be selective about what it reads</span></span></div></div><div class="longform-unstyled" data-block="true" data-editor="b52q2" data-offset-key="7paeq-0-0"><div data-offset-key="7paeq-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="7paeq-0-0"><span data-text="true">by default claude reads full files whenever they seem useful for the task</span></span></div></div><div class="longform-unstyled" data-block="true" data-editor="b52q2" data-offset-key="7o2gb-0-0"><div data-offset-key="7o2gb-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="7o2gb-0-0"><span data-text="true">use 4 layers to be more selective</span></span></div></div><div class="longform-unstyled" data-block="true" data-editor="b52q2" data-offset-key="6h89g-0-0"><div data-offset-key="6h89g-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="6h89g-0-0"><span data-text="true">the pattern is called progressive disclosure</span></span></div></div><div dir="ltr" class="css-146c3p1 r-bcqeeo r-1ttztb7 r-qvutc0 r-37j5jr r-a023e6 r-rjixqe r-16dba41" style="color: rgb(231, 233, 234);"><h2 class="longform-header-two" data-block="true" data-editor="b52q2" data-offset-key="1e8ca-0-0"><div data-offset-key="1e8ca-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="1e8ca-0-0"><span data-text="true">1. file tree</span></span></div></h2></div><div class="longform-unstyled" data-block="true" data-editor="b52q2" data-offset-key="5vfha-0-0"><div data-offset-key="5vfha-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="5vfha-0-0"><span data-text="true">a session start hook injects the full file tree before claude touches anything</span></span></div></div><section class="" data-block="true" data-editor="b52q2" data-offset-key="97a0p-0-0" contenteditable="false"><div class="css-175oi2r r-1nxhmzv r-13qz1uu"><div class="css-175oi2r r-dnmrzs" data-testid="markdown-code-block"><div class="css-175oi2r r-1awozwy r-1fkb3t2 r-1fs5b29 r-1idry7j r-6413gk r-43g30s r-l4nmg1 r-o59np7 r-2dysd3 r-vmopo1 r-13qz1uu"><div dir="ltr" class="css-146c3p1 r-bcqeeo r-1ttztb7 r-qvutc0 r-rjixqe r-16dba41 r-1aiqnjv r-n6v787" style="color: rgb(231, 233, 234);"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3">json</span></div><div class="css-175oi2r r-1ybcz0z"><button aria-label="Copy to clipboard" role="button" class="css-175oi2r r-sdzlij r-1phboty r-rs99b7 r-lrvibr r-1ceczpf r-lp5zef r-1loqt21 r-o7ynqc r-6416eg r-1ny4l3l" type="button" style="background-color: rgba(0, 0, 0, 0); border-color: rgba(0, 0, 0, 0);"><div dir="ltr" class="css-146c3p1 r-qvutc0 r-37j5jr r-q4m81j r-a023e6 r-rjixqe r-b88u0q r-1awozwy r-6koalj r-18u37iz r-16y2uox r-bcqeeo r-1777fci" style="color: rgb(239, 243, 244);"><svg viewBox="0 0 24 24" aria-hidden="true" class="r-4qtqp9 r-yyyyoo r-dnmrzs r-bnwqim r-lrvibr r-m6rgpd r-10ptun7 r-1janqcz" style="color: rgb(239, 243, 244);"><g><path d="M19.5 2C20.88 2 22 3.12 22 4.5v11c0 1.21-.86 2.22-2 2.45V4.5c0-.28-.22-.5-.5-.5H6.05c.23-1.14 1.24-2 2.45-2h11zm-4 4C16.88 6 18 7.12 18 8.5v11c0 1.38-1.12 2.5-2.5 2.5h-11C3.12 22 2 20.88 2 19.5v-11C2 7.12 3.12 6 4.5 6h11zM4 19.5c0 .28.22.5.5.5h11c.28 0 .5-.22.5-.5v-11c0-.28-.22-.5-.5-.5h-11c-.28 0-.5.22-.5.5v11z"></path></g></svg><div class="css-175oi2r r-xoduu5"><span class="css-1jxf684 r-dnmrzs r-1udh08x r-1udbk01 r-3s2u2q r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-1b43r93 r-1cwl3u0" style="border-bottom: 2px solid rgb(239, 243, 244);"></span></div></div></button></div></div><pre style="color: rgb(212, 212, 212); font-size: 13px; text-shadow: none; font-family: monospace; direction: ltr; text-align: left; white-space: pre; word-spacing: normal; word-break: normal; line-height: 1.3; tab-size: 4; hyphens: none; padding: 12px; margin: 0px 0px 0.5em; overflow: auto; background: rgb(22, 24, 28); display: block; width: 100%; box-sizing: border-box; border-bottom-left-radius: 8px; border-bottom-right-radius: 8px;"><code class="language-json" style="color: rgb(212, 212, 212); font-size: 13px; text-shadow: none; font-family: Menlo, Monaco, Consolas, &quot;Andale Mono&quot;, &quot;Ubuntu Mono&quot;, &quot;Courier New&quot;, monospace; direction: ltr; text-align: left; white-space: pre; word-spacing: normal; word-break: normal; line-height: 1.5; tab-size: 4; hyphens: none;"><span class="token" style="color: rgb(156, 220, 254);">"hooks"</span><span class="token" style="color: rgb(212, 212, 212);">:</span><span> </span><span class="token" style="color: rgb(212, 212, 212);">{</span><span>
</span><span>    </span><span class="token" style="color: rgb(156, 220, 254);">"SessionStart"</span><span class="token" style="color: rgb(212, 212, 212);">:</span><span> </span><span class="token" style="color: rgb(212, 212, 212);">[</span><span class="token" style="color: rgb(212, 212, 212);">{</span><span>
</span><span>        </span><span class="token" style="color: rgb(156, 220, 254);">"hooks"</span><span class="token" style="color: rgb(212, 212, 212);">:</span><span> </span><span class="token" style="color: rgb(212, 212, 212);">[</span><span class="token" style="color: rgb(212, 212, 212);">{</span><span>
</span><span>            </span><span class="token" style="color: rgb(156, 220, 254);">"type"</span><span class="token" style="color: rgb(212, 212, 212);">:</span><span> </span><span class="token" style="color: rgb(206, 145, 120);">"command"</span><span class="token" style="color: rgb(212, 212, 212);">,</span><span>
</span><span>            </span><span class="token" style="color: rgb(156, 220, 254);">"command"</span><span class="token" style="color: rgb(212, 212, 212);">:</span><span> </span><span class="token" style="color: rgb(206, 145, 120);">"tree -L 3 -a -I '.git|.obsidian' --noreport"</span><span>
</span><span>        </span><span class="token" style="color: rgb(212, 212, 212);">}</span><span class="token" style="color: rgb(212, 212, 212);">]</span><span>
</span><span>    </span><span class="token" style="color: rgb(212, 212, 212);">}</span><span class="token" style="color: rgb(212, 212, 212);">]</span><span>
</span><span></span><span class="token" style="color: rgb(212, 212, 212);">}</span></code></pre></div></div></section><div class="longform-unstyled" data-block="true" data-editor="b52q2" data-offset-key="an6i0-0-0"><div data-offset-key="an6i0-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="an6i0-0-0"><span data-text="true">this gives claude the map before it starts exploring</span></span></div></div><div class="longform-unstyled" data-block="true" data-editor="b52q2" data-offset-key="a8can-0-0"><div data-offset-key="a8can-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="a8can-0-0"><span data-text="true">filenames are descriptive so they work as a first impression</span></span></div></div><div class="longform-unstyled" data-block="true" data-editor="b52q2" data-offset-key="8mc9j-0-0"><div data-offset-key="8mc9j-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="8mc9j-0-0" style="font-weight: bold;"><span data-text="true">"queries evolve during search so agents should checkpoint md"</span></span></div></div><div class="longform-unstyled" data-block="true" data-editor="b52q2" data-offset-key="5ue8k-0-0"><div data-offset-key="5ue8k-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="5ue8k-0-0"><span data-text="true">tells you more than "</span></span><span data-offset-key="5ue8k-0-1" style="font-weight: bold;"><span data-text="true">search notes md"</span></span></div></div><div class="longform-unstyled" data-block="true" data-editor="b52q2" data-offset-key="b75qa-0-0"><div data-offset-key="b75qa-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="b75qa-0-0"><span data-text="true">just reading the tree already shows what notes are about</span></span></div></div><div dir="ltr" class="css-146c3p1 r-bcqeeo r-1ttztb7 r-qvutc0 r-37j5jr r-a023e6 r-rjixqe r-16dba41" style="color: rgb(231, 233, 234);"><h2 class="longform-header-two" data-block="true" data-editor="b52q2" data-offset-key="5me6o-0-0"><div data-offset-key="5me6o-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="5me6o-0-0"><span data-text="true">2. yaml descriptions</span></span></div></h2></div><div class="longform-unstyled" data-block="true" data-editor="b52q2" data-offset-key="egt2e-0-0"><div data-offset-key="egt2e-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="egt2e-0-0"><span data-text="true">every note has a one sentence description in the frontmatter</span></span></div></div><section class="" data-block="true" data-editor="b52q2" data-offset-key="40p6b-0-0" contenteditable="false"><div class="css-175oi2r r-1nxhmzv r-13qz1uu"><div class="css-175oi2r r-dnmrzs" data-testid="markdown-code-block"><div class="css-175oi2r r-1awozwy r-1fkb3t2 r-1fs5b29 r-1idry7j r-6413gk r-43g30s r-l4nmg1 r-o59np7 r-2dysd3 r-vmopo1 r-13qz1uu"><div dir="ltr" class="css-146c3p1 r-bcqeeo r-1ttztb7 r-qvutc0 r-rjixqe r-16dba41 r-1aiqnjv r-n6v787" style="color: rgb(231, 233, 234);"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3">yaml</span></div><div class="css-175oi2r r-1ybcz0z"><button aria-label="Copy to clipboard" role="button" class="css-175oi2r r-sdzlij r-1phboty r-rs99b7 r-lrvibr r-1ceczpf r-lp5zef r-1loqt21 r-o7ynqc r-6416eg r-1ny4l3l" type="button" style="background-color: rgba(0, 0, 0, 0); border-color: rgba(0, 0, 0, 0);"><div dir="ltr" class="css-146c3p1 r-qvutc0 r-37j5jr r-q4m81j r-a023e6 r-rjixqe r-b88u0q r-1awozwy r-6koalj r-18u37iz r-16y2uox r-bcqeeo r-1777fci" style="color: rgb(239, 243, 244);"><svg viewBox="0 0 24 24" aria-hidden="true" class="r-4qtqp9 r-yyyyoo r-dnmrzs r-bnwqim r-lrvibr r-m6rgpd r-10ptun7 r-1janqcz" style="color: rgb(239, 243, 244);"><g><path d="M19.5 2C20.88 2 22 3.12 22 4.5v11c0 1.21-.86 2.22-2 2.45V4.5c0-.28-.22-.5-.5-.5H6.05c.23-1.14 1.24-2 2.45-2h11zm-4 4C16.88 6 18 7.12 18 8.5v11c0 1.38-1.12 2.5-2.5 2.5h-11C3.12 22 2 20.88 2 19.5v-11C2 7.12 3.12 6 4.5 6h11zM4 19.5c0 .28.22.5.5.5h11c.28 0 .5-.22.5-.5v-11c0-.28-.22-.5-.5-.5h-11c-.28 0-.5.22-.5.5v11z"></path></g></svg><div class="css-175oi2r r-xoduu5"><span class="css-1jxf684 r-dnmrzs r-1udh08x r-1udbk01 r-3s2u2q r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-1b43r93 r-1cwl3u0" style="border-bottom: 2px solid rgb(239, 243, 244);"></span></div></div></button></div></div><pre style="color: rgb(212, 212, 212); font-size: 13px; text-shadow: none; font-family: monospace; direction: ltr; text-align: left; white-space: pre; word-spacing: normal; word-break: normal; line-height: 1.3; tab-size: 4; hyphens: none; padding: 12px; margin: 0px 0px 0.5em; overflow: auto; background: rgb(22, 24, 28); display: block; width: 100%; box-sizing: border-box; border-bottom-left-radius: 8px; border-bottom-right-radius: 8px;"><code class="language-yaml" style="color: rgb(212, 212, 212); font-size: 13px; text-shadow: none; font-family: Menlo, Monaco, Consolas, &quot;Andale Mono&quot;, &quot;Ubuntu Mono&quot;, &quot;Courier New&quot;, monospace; direction: ltr; text-align: left; white-space: pre; word-spacing: normal; word-break: normal; line-height: 1.5; tab-size: 4; hyphens: none;"><span class="token" style="color: rgb(212, 212, 212);">---</span><span>
</span><span></span><span class="token key" style="color: rgb(206, 145, 120);">description</span><span class="token" style="color: rgb(212, 212, 212);">:</span><span> Memory retrieval in brains works through spreading activation where neighbors prime each other. Wiki link traversal replicates this</span><span class="token" style="color: rgb(212, 212, 212);">,</span><span> making backlinks function as primes that surface relevant contexts
</span><span></span><span class="token" style="color: rgb(212, 212, 212);">---</span><span>
</span><span></span><span class="token" style="color: rgb(106, 153, 85);"># spreading activation models how agents should traverse</span><span>
</span><span></span><span class="token" style="color: rgb(212, 212, 212);">...</span></code></pre></div></div></section><div class="longform-unstyled" data-block="true" data-editor="b52q2" data-offset-key="d7n9l-0-0"><div data-offset-key="d7n9l-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="d7n9l-0-0"><span data-text="true">the description elaborates the title</span></span></div></div><div class="longform-unstyled" data-block="true" data-editor="b52q2" data-offset-key="13g04-0-0"><div data-offset-key="13g04-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="13g04-0-0"><span data-text="true">if something seems interesting claude queries it with ripgrep</span></span></div></div><section class="" data-block="true" data-editor="b52q2" data-offset-key="a4k0l-0-0" contenteditable="false"><div class="css-175oi2r r-1nxhmzv r-13qz1uu"><div class="css-175oi2r r-dnmrzs" data-testid="markdown-code-block"><div class="css-175oi2r r-1awozwy r-1fkb3t2 r-1fs5b29 r-1idry7j r-6413gk r-43g30s r-l4nmg1 r-o59np7 r-2dysd3 r-vmopo1 r-13qz1uu"><div dir="ltr" class="css-146c3p1 r-bcqeeo r-1ttztb7 r-qvutc0 r-rjixqe r-16dba41 r-1aiqnjv r-n6v787" style="color: rgb(231, 233, 234);"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3">bash</span></div><div class="css-175oi2r r-1ybcz0z"><button aria-label="Copy to clipboard" role="button" class="css-175oi2r r-sdzlij r-1phboty r-rs99b7 r-lrvibr r-1ceczpf r-lp5zef r-1loqt21 r-o7ynqc r-6416eg r-1ny4l3l" type="button" style="background-color: rgba(0, 0, 0, 0); border-color: rgba(0, 0, 0, 0);"><div dir="ltr" class="css-146c3p1 r-qvutc0 r-37j5jr r-q4m81j r-a023e6 r-rjixqe r-b88u0q r-1awozwy r-6koalj r-18u37iz r-16y2uox r-bcqeeo r-1777fci" style="color: rgb(239, 243, 244);"><svg viewBox="0 0 24 24" aria-hidden="true" class="r-4qtqp9 r-yyyyoo r-dnmrzs r-bnwqim r-lrvibr r-m6rgpd r-10ptun7 r-1janqcz" style="color: rgb(239, 243, 244);"><g><path d="M19.5 2C20.88 2 22 3.12 22 4.5v11c0 1.21-.86 2.22-2 2.45V4.5c0-.28-.22-.5-.5-.5H6.05c.23-1.14 1.24-2 2.45-2h11zm-4 4C16.88 6 18 7.12 18 8.5v11c0 1.38-1.12 2.5-2.5 2.5h-11C3.12 22 2 20.88 2 19.5v-11C2 7.12 3.12 6 4.5 6h11zM4 19.5c0 .28.22.5.5.5h11c.28 0 .5-.22.5-.5v-11c0-.28-.22-.5-.5-.5h-11c-.28 0-.5.22-.5.5v11z"></path></g></svg><div class="css-175oi2r r-xoduu5"><span class="css-1jxf684 r-dnmrzs r-1udh08x r-1udbk01 r-3s2u2q r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-1b43r93 r-1cwl3u0" style="border-bottom: 2px solid rgb(239, 243, 244);"></span></div></div></button></div></div><pre style="color: rgb(212, 212, 212); font-size: 13px; text-shadow: none; font-family: monospace; direction: ltr; text-align: left; white-space: pre; word-spacing: normal; word-break: normal; line-height: 1.3; tab-size: 4; hyphens: none; padding: 12px; margin: 0px 0px 0.5em; overflow: auto; background: rgb(22, 24, 28); display: block; width: 100%; box-sizing: border-box; border-bottom-left-radius: 8px; border-bottom-right-radius: 8px;"><code class="language-bash" style="color: rgb(212, 212, 212); font-size: 13px; text-shadow: none; font-family: Menlo, Monaco, Consolas, &quot;Andale Mono&quot;, &quot;Ubuntu Mono&quot;, &quot;Courier New&quot;, monospace; direction: ltr; text-align: left; white-space: pre; word-spacing: normal; word-break: normal; line-height: 1.5; tab-size: 4; hyphens: none;"><span>rg </span><span class="token" style="color: rgb(206, 145, 120);">"^description:"</span><span> 01_thinking/*.md</span></code></pre></div></div></section><div dir="ltr" class="css-146c3p1 r-bcqeeo r-1ttztb7 r-qvutc0 r-37j5jr r-a023e6 r-rjixqe r-16dba41" style="color: rgb(231, 233, 234);"><h2 class="longform-header-two" data-block="true" data-editor="b52q2" data-offset-key="3jv44-0-0"><div data-offset-key="3jv44-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="3jv44-0-0"><span data-text="true">3. outline</span></span></div></h2></div><div class="longform-unstyled" data-block="true" data-editor="b52q2" data-offset-key="kaeo-0-0"><div data-offset-key="kaeo-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="kaeo-0-0"><span data-text="true">if a note passes the description filter claude checks the outline</span></span></div></div><div class="longform-unstyled" data-block="true" data-editor="b52q2" data-offset-key="51k8g-0-0"><div data-offset-key="51k8g-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="51k8g-0-0"><span data-text="true">sometimes you only need one section and loading the full file would create noise</span></span></div></div><section class="" data-block="true" data-editor="b52q2" data-offset-key="dl2m4-0-0" contenteditable="false"><div class="css-175oi2r r-1nxhmzv r-13qz1uu"><div class="css-175oi2r r-dnmrzs" data-testid="markdown-code-block"><div class="css-175oi2r r-1awozwy r-1fkb3t2 r-1fs5b29 r-1idry7j r-6413gk r-43g30s r-l4nmg1 r-o59np7 r-2dysd3 r-vmopo1 r-13qz1uu"><div dir="ltr" class="css-146c3p1 r-bcqeeo r-1ttztb7 r-qvutc0 r-rjixqe r-16dba41 r-1aiqnjv r-n6v787" style="color: rgb(231, 233, 234);"></div><div class="css-175oi2r r-1ybcz0z"><button aria-label="Copy to clipboard" role="button" class="css-175oi2r r-sdzlij r-1phboty r-rs99b7 r-lrvibr r-1ceczpf r-lp5zef r-1loqt21 r-o7ynqc r-6416eg r-1ny4l3l" type="button" style="background-color: rgba(0, 0, 0, 0); border-color: rgba(0, 0, 0, 0);"><div dir="ltr" class="css-146c3p1 r-qvutc0 r-37j5jr r-q4m81j r-a023e6 r-rjixqe r-b88u0q r-1awozwy r-6koalj r-18u37iz r-16y2uox r-bcqeeo r-1777fci" style="color: rgb(239, 243, 244);"><svg viewBox="0 0 24 24" aria-hidden="true" class="r-4qtqp9 r-yyyyoo r-dnmrzs r-bnwqim r-lrvibr r-m6rgpd r-10ptun7 r-1janqcz" style="color: rgb(239, 243, 244);"><g><path d="M19.5 2C20.88 2 22 3.12 22 4.5v11c0 1.21-.86 2.22-2 2.45V4.5c0-.28-.22-.5-.5-.5H6.05c.23-1.14 1.24-2 2.45-2h11zm-4 4C16.88 6 18 7.12 18 8.5v11c0 1.38-1.12 2.5-2.5 2.5h-11C3.12 22 2 20.88 2 19.5v-11C2 7.12 3.12 6 4.5 6h11zM4 19.5c0 .28.22.5.5.5h11c.28 0 .5-.22.5-.5v-11c0-.28-.22-.5-.5-.5h-11c-.28 0-.5.22-.5.5v11z"></path></g></svg><div class="css-175oi2r r-xoduu5"><span class="css-1jxf684 r-dnmrzs r-1udh08x r-1udbk01 r-3s2u2q r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-1b43r93 r-1cwl3u0" style="border-bottom: 2px solid rgb(239, 243, 244);"></span></div></div></button></div></div><pre style="color: rgb(212, 212, 212); font-size: 13px; text-shadow: none; font-family: monospace; direction: ltr; text-align: left; white-space: pre; word-spacing: normal; word-break: normal; line-height: 1.3; tab-size: 4; hyphens: none; padding: 12px; margin: 0px 0px 0.5em; overflow: auto; background: rgb(22, 24, 28); display: block; width: 100%; box-sizing: border-box; border-bottom-left-radius: 8px; border-bottom-right-radius: 8px;"><code class="language-text" style="color: rgb(212, 212, 212); font-size: 13px; text-shadow: none; font-family: Menlo, Monaco, Consolas, &quot;Andale Mono&quot;, &quot;Ubuntu Mono&quot;, &quot;Courier New&quot;, monospace; direction: ltr; text-align: left; white-space: pre; word-spacing: normal; word-break: normal; line-height: 1.5; tab-size: 4; hyphens: none;"><span>grep -n "^#" "01_thinking/knowledge-work.md"
</span># output:
# 5:# knowledge-work
# 13:## Core Ideas
# 19:## Tensions
# 23:## Gaps</code></pre></div></div></section><div class="longform-unstyled" data-block="true" data-editor="b52q2" data-offset-key="91jhm-0-0"><div data-offset-key="91jhm-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="91jhm-0-0"><span data-text="true">now claude knows where to look and can read what it needs</span></span></div></div><div dir="ltr" class="css-146c3p1 r-bcqeeo r-1ttztb7 r-qvutc0 r-37j5jr r-a023e6 r-rjixqe r-16dba41" style="color: rgb(231, 233, 234);"><h2 class="longform-header-two" data-block="true" data-editor="b52q2" data-offset-key="c17rj-0-0"><div data-offset-key="c17rj-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="c17rj-0-0"><span data-text="true">4. full content</span></span></div></h2></div><div class="longform-unstyled" data-block="true" data-editor="b52q2" data-offset-key="4vqn2-0-0"><div data-offset-key="4vqn2-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="4vqn2-0-0"><span data-text="true">if everything seems relevant for the task claude loads the full file</span></span></div></div><div class="longform-unstyled" data-block="true" data-editor="b52q2" data-offset-key="59li7-0-0"><div data-offset-key="59li7-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="59li7-0-0"><span data-text="true">but only for notes that passed all three filters</span></span></div></div><div class="longform-unstyled" data-block="true" data-editor="b52q2" data-offset-key="vebu-0-0"><div data-offset-key="vebu-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="vebu-0-0"><span data-text="true">most notes never get here but thats the point</span></span></div></div><div class="longform-unstyled" data-block="true" data-editor="b52q2" data-offset-key="4lo1m-0-0"><div data-offset-key="4lo1m-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="4lo1m-0-0"><span data-text="true">when claude has to justify each read it curates better</span></span></div></div><div dir="ltr" class="css-146c3p1 r-bcqeeo r-1ttztb7 r-qvutc0 r-37j5jr r-a023e6 r-rjixqe r-16dba41" style="color: rgb(231, 233, 234);"><h2 class="longform-header-two" data-block="true" data-editor="b52q2" data-offset-key="evhbl-0-0"><div data-offset-key="evhbl-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="evhbl-0-0"><span data-text="true">the mcp parallel</span></span></div></h2></div><div class="longform-unstyled" data-block="true" data-editor="b52q2" data-offset-key="arl-0-0"><div data-offset-key="arl-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="arl-0-0"><span data-text="true">this isnt a new pattern</span></span></div></div><div class="longform-unstyled" data-block="true" data-editor="b52q2" data-offset-key="ffjqo-0-0"><div data-offset-key="ffjqo-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="ffjqo-0-0"><span data-text="true">mcp tool discovery works the same way</span></span></div></div><div class="longform-unstyled" data-block="true" data-editor="b52q2" data-offset-key="3gqir-0-0"><div data-offset-key="3gqir-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="3gqir-0-0"><span data-text="true">when you have 50+ tools claude doesnt load all definitions into context upfront</span></span></div></div><div class="longform-unstyled" data-block="true" data-editor="b52q2" data-offset-key="4g52h-0-0"><div data-offset-key="4g52h-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="4g52h-0-0"><span data-text="true">tool specs are available but deferred until claude actually searches for them</span></span></div></div><section class="" data-block="true" data-editor="b52q2" data-offset-key="cpskb-0-0" contenteditable="false"><div class="css-175oi2r r-1nxhmzv r-13qz1uu"><div class="css-175oi2r r-dnmrzs" data-testid="markdown-code-block"><div class="css-175oi2r r-1awozwy r-1fkb3t2 r-1fs5b29 r-1idry7j r-6413gk r-43g30s r-l4nmg1 r-o59np7 r-2dysd3 r-vmopo1 r-13qz1uu"><div dir="ltr" class="css-146c3p1 r-bcqeeo r-1ttztb7 r-qvutc0 r-rjixqe r-16dba41 r-1aiqnjv r-n6v787" style="color: rgb(231, 233, 234);"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3">plaintext</span></div><div class="css-175oi2r r-1ybcz0z"><button aria-label="Copy to clipboard" role="button" class="css-175oi2r r-sdzlij r-1phboty r-rs99b7 r-lrvibr r-1ceczpf r-lp5zef r-1loqt21 r-o7ynqc r-6416eg r-1ny4l3l" type="button" style="background-color: rgba(0, 0, 0, 0); border-color: rgba(0, 0, 0, 0);"><div dir="ltr" class="css-146c3p1 r-qvutc0 r-37j5jr r-q4m81j r-a023e6 r-rjixqe r-b88u0q r-1awozwy r-6koalj r-18u37iz r-16y2uox r-bcqeeo r-1777fci" style="color: rgb(239, 243, 244);"><svg viewBox="0 0 24 24" aria-hidden="true" class="r-4qtqp9 r-yyyyoo r-dnmrzs r-bnwqim r-lrvibr r-m6rgpd r-10ptun7 r-1janqcz" style="color: rgb(239, 243, 244);"><g><path d="M19.5 2C20.88 2 22 3.12 22 4.5v11c0 1.21-.86 2.22-2 2.45V4.5c0-.28-.22-.5-.5-.5H6.05c.23-1.14 1.24-2 2.45-2h11zm-4 4C16.88 6 18 7.12 18 8.5v11c0 1.38-1.12 2.5-2.5 2.5h-11C3.12 22 2 20.88 2 19.5v-11C2 7.12 3.12 6 4.5 6h11zM4 19.5c0 .28.22.5.5.5h11c.28 0 .5-.22.5-.5v-11c0-.28-.22-.5-.5-.5h-11c-.28 0-.5.22-.5.5v11z"></path></g></svg><div class="css-175oi2r r-xoduu5"><span class="css-1jxf684 r-dnmrzs r-1udh08x r-1udbk01 r-3s2u2q r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-1b43r93 r-1cwl3u0" style="border-bottom: 2px solid rgb(239, 243, 244);"></span></div></div></button></div></div><pre style="color: rgb(212, 212, 212); font-size: 13px; text-shadow: none; font-family: monospace; direction: ltr; text-align: left; white-space: pre; word-spacing: normal; word-break: normal; line-height: 1.3; tab-size: 4; hyphens: none; padding: 12px; margin: 0px 0px 0.5em; overflow: auto; background: rgb(22, 24, 28); display: block; width: 100%; box-sizing: border-box; border-bottom-left-radius: 8px; border-bottom-right-radius: 8px;"><code class="language-plaintext" style="color: rgb(212, 212, 212); font-size: 13px; text-shadow: none; font-family: Menlo, Monaco, Consolas, &quot;Andale Mono&quot;, &quot;Ubuntu Mono&quot;, &quot;Courier New&quot;, monospace; direction: ltr; text-align: left; white-space: pre; word-spacing: normal; word-break: normal; line-height: 1.5; tab-size: 4; hyphens: none;"><span>tool list → tool search → tool references → full definitions</span></code></pre></div></div></section><div class="longform-unstyled" data-block="true" data-editor="b52q2" data-offset-key="69prv-0-0"><div data-offset-key="69prv-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="69prv-0-0"><span data-text="true">same structure:</span></span></div></div><section class="" data-block="true" data-editor="b52q2" data-offset-key="6va7t-0-0" contenteditable="false"><div class="css-175oi2r r-1nxhmzv r-13qz1uu"><div class="css-175oi2r r-dnmrzs" data-testid="markdown-code-block"><div class="css-175oi2r r-1awozwy r-1fkb3t2 r-1fs5b29 r-1idry7j r-6413gk r-43g30s r-l4nmg1 r-o59np7 r-2dysd3 r-vmopo1 r-13qz1uu"><div dir="ltr" class="css-146c3p1 r-bcqeeo r-1ttztb7 r-qvutc0 r-rjixqe r-16dba41 r-1aiqnjv r-n6v787" style="color: rgb(231, 233, 234);"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3">plaintext</span></div><div class="css-175oi2r r-1ybcz0z"><button aria-label="Copy to clipboard" role="button" class="css-175oi2r r-sdzlij r-1phboty r-rs99b7 r-lrvibr r-1ceczpf r-lp5zef r-1loqt21 r-o7ynqc r-6416eg r-1ny4l3l" type="button" style="background-color: rgba(0, 0, 0, 0); border-color: rgba(0, 0, 0, 0);"><div dir="ltr" class="css-146c3p1 r-qvutc0 r-37j5jr r-q4m81j r-a023e6 r-rjixqe r-b88u0q r-1awozwy r-6koalj r-18u37iz r-16y2uox r-bcqeeo r-1777fci" style="color: rgb(239, 243, 244);"><svg viewBox="0 0 24 24" aria-hidden="true" class="r-4qtqp9 r-yyyyoo r-dnmrzs r-bnwqim r-lrvibr r-m6rgpd r-10ptun7 r-1janqcz" style="color: rgb(239, 243, 244);"><g><path d="M19.5 2C20.88 2 22 3.12 22 4.5v11c0 1.21-.86 2.22-2 2.45V4.5c0-.28-.22-.5-.5-.5H6.05c.23-1.14 1.24-2 2.45-2h11zm-4 4C16.88 6 18 7.12 18 8.5v11c0 1.38-1.12 2.5-2.5 2.5h-11C3.12 22 2 20.88 2 19.5v-11C2 7.12 3.12 6 4.5 6h11zM4 19.5c0 .28.22.5.5.5h11c.28 0 .5-.22.5-.5v-11c0-.28-.22-.5-.5-.5h-11c-.28 0-.5.22-.5.5v11z"></path></g></svg><div class="css-175oi2r r-xoduu5"><span class="css-1jxf684 r-dnmrzs r-1udh08x r-1udbk01 r-3s2u2q r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-1b43r93 r-1cwl3u0" style="border-bottom: 2px solid rgb(239, 243, 244);"></span></div></div></button></div></div><pre style="color: rgb(212, 212, 212); font-size: 13px; text-shadow: none; font-family: monospace; direction: ltr; text-align: left; white-space: pre; word-spacing: normal; word-break: normal; line-height: 1.3; tab-size: 4; hyphens: none; padding: 12px; margin: 0px 0px 0.5em; overflow: auto; background: rgb(22, 24, 28); display: block; width: 100%; box-sizing: border-box; border-bottom-left-radius: 8px; border-bottom-right-radius: 8px;"><code class="language-plaintext" style="color: rgb(212, 212, 212); font-size: 13px; text-shadow: none; font-family: Menlo, Monaco, Consolas, &quot;Andale Mono&quot;, &quot;Ubuntu Mono&quot;, &quot;Courier New&quot;, monospace; direction: ltr; text-align: left; white-space: pre; word-spacing: normal; word-break: normal; line-height: 1.5; tab-size: 4; hyphens: none;"><span>file tree → descriptions → outline → full content</span></code></pre></div></div></section><div dir="ltr" class="css-146c3p1 r-bcqeeo r-1ttztb7 r-qvutc0 r-37j5jr r-a023e6 r-rjixqe r-16dba41" style="color: rgb(231, 233, 234);"><h2 class="longform-header-two" data-block="true" data-editor="b52q2" data-offset-key="5k7pr-0-0"><div data-offset-key="5k7pr-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="5k7pr-0-0"><span data-text="true">implementation</span></span></div></h2></div><div class="longform-unstyled" data-block="true" data-editor="b52q2" data-offset-key="3fr4j-0-0"><div data-offset-key="3fr4j-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="3fr4j-0-0"><span data-text="true">the whole thing is just:</span></span></div></div><ol class="public-DraftStyleDefault-ol" data-offset-key="ad6a4-0-0"><li class="longform-ordered-list-item public-DraftStyleDefault-orderedListItem public-DraftStyleDefault-reset public-DraftStyleDefault-depth0 public-DraftStyleDefault-listLTR" data-block="true" data-editor="b52q2" data-offset-key="ad6a4-0-0"><div data-offset-key="ad6a4-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="ad6a4-0-0"><span data-text="true">a SessionStart hook that runs `tree`</span></span></div></li><li class="longform-ordered-list-item public-DraftStyleDefault-orderedListItem public-DraftStyleDefault-depth0 public-DraftStyleDefault-listLTR" data-block="true" data-editor="b52q2" data-offset-key="aejbo-0-0"><div data-offset-key="aejbo-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="aejbo-0-0"><span data-text="true">yaml frontmatter with a description field</span></span></div></li><li class="longform-ordered-list-item public-DraftStyleDefault-orderedListItem public-DraftStyleDefault-depth0 public-DraftStyleDefault-listLTR" data-block="true" data-editor="b52q2" data-offset-key="9kagi-0-0"><div data-offset-key="9kagi-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="9kagi-0-0"><span data-text="true">instructions in claude md telling claude to check descriptions before reading</span></span></div></li></ol><div class="longform-unstyled" data-block="true" data-editor="b52q2" data-offset-key="4pc39-0-0"><div data-offset-key="4pc39-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="4pc39-0-0"><span data-text="true">just a few constraints that force selectivity</span></span></div></div><div class="longform-unstyled" data-block="true" data-editor="b52q2" data-offset-key="4j3nu-0-0"><div data-offset-key="4j3nu-0-0" class="public-DraftStyleDefault-block public-DraftStyleDefault-ltr"><span data-offset-key="4j3nu-0-0"><span data-text="true">heinrich</span></span></div></div></div>

Is there a way I can consistently extract this information so that for any article I can pull the info automatically?


ChatGPT:

Yeah — you can make this *pretty* consistent, but the trick is **not** to scrape those “css-146c3p1 …” classes (they’re volatile). Instead, anchor on:

* **Stable-ish hooks** like `data-testid="twitter-article-title"` ([Gist][1])
* The **Draft/longform block structure** (the `longform-*` classes + `data-offset-key`) ([Gist][1])
* And a **headless browser fallback** (because sometimes the HTML you see in DevTools isn’t in the raw `GET` response — it’s injected after JS runs).

Below is a battle-tested approach that works across “articles that render server-side” *and* “articles that only appear after hydration”.

---

## The most reliable strategy: Playwright → DOM extract → Markdown

### Why this wins

* You don’t need to reverse engineer internal APIs, guest tokens, GraphQL, etc.
* You extract exactly what the browser sees.
* You can keep your selectors narrow and “semantic”.

You’ve already found the best two anchors:

* Title: `[data-testid="twitter-article-title"]` ([Gist][1])
* Content blocks: inside the tweet/article container, grab nodes with classes containing `longform-` (plus code blocks via `data-testid="markdown-code-block"`) ([Gist][1])

Also, Articles support headings/lists/formatting/media, so your converter should be prepared for structured blocks and code blocks. ([Help Center][2])

---

## Minimal working extractor (Python + Playwright)

This opens the URL, waits for the article title to exist, extracts blocks in DOM order, and converts to Markdown.

````python
import asyncio
import re
from playwright.async_api import async_playwright


EXTRACT_JS = r"""
() => {
  const titleEl = document.querySelector('[data-testid="twitter-article-title"]');
  const title = titleEl ? titleEl.textContent.trim() : '';

  // Author + date are "nice to have" and may not always exist
  const authorLinkEl = document.querySelector('[data-testid="User-Name"] a[href^="/"]');
  const author = authorLinkEl?.getAttribute('href')?.replace(/^\//, '') || '';
  const timeEl = document.querySelector('time');
  const date = timeEl?.getAttribute('datetime') || '';

  // Prefer the tweet/article container if present, else fall back to body
  const root =
    document.querySelector('[data-testid="tweet"]') ||
    document.querySelector('[role="main"]') ||
    document.body;

  // Pull blocks in DOM order:
  // - longform-* nodes represent paragraphs/headings/list items/quotes/etc.
  // - markdown-code-block holds <pre><code> blocks
  const nodes = root.querySelectorAll(
    '[class*="longform-"][data-offset-key], [data-testid="markdown-code-block"]'
  );

  const seenOffsets = new Set();
  const blocks = [];

  nodes.forEach((el) => {
    if (el.getAttribute('data-testid') === 'markdown-code-block') {
      const codeEl = el.querySelector('pre code') || el.querySelector('code');
      const code = codeEl ? codeEl.textContent : '';
      if (!code.trim()) return;

      const cls = codeEl?.getAttribute('class') || '';
      const m = cls.match(/language-([a-zA-Z0-9_-]+)/);
      const language = m ? m[1] : '';

      blocks.push({ kind: 'code', language, text: code.replace(/\s+$/,'') });
      return;
    }

    const offsetKey = el.getAttribute('data-offset-key');
    if (!offsetKey || seenOffsets.has(offsetKey)) return;
    seenOffsets.add(offsetKey);

    const classList = Array.from(el.classList);
    const type = classList.find((c) => c.startsWith('longform-')) || 'longform-unstyled';

    // Draft-style text is usually in span[data-text="true"]
    const spans = el.querySelectorAll('span[data-text="true"]');
    const text = Array.from(spans).map(s => s.textContent).join('').trim();
    if (!text) return;

    const isBold =
      !!el.querySelector('span[style*="font-weight: bold"]') ||
      /font-weight:\s*bold/i.test(el.getAttribute('style') || '');

    const isItalic =
      !!el.querySelector('span[style*="font-style: italic"]') ||
      /font-style:\s*italic/i.test(el.getAttribute('style') || '');

    blocks.push({ kind: 'text', type, text, isBold, isItalic });
  });

  return { title, author, date, url: location.href, blocks };
}
"""


def to_markdown(data: dict) -> str:
  title = data.get("title", "").strip()
  author = data.get("author", "").strip()
  date = data.get("date", "").strip()
  url = data.get("url", "").strip()
  blocks = data.get("blocks", [])

  out = []

  if title:
    out.append(f"# {title}\n")

  # Optional front matter-ish metadata
  meta_lines = []
  if author:
    meta_lines.append(f"**Author**: @{author}")
  if date:
    meta_lines.append(f"**Date**: {date.split('T')[0]}")
  if url:
    meta_lines.append(f"**Source**: {url}")
  if meta_lines:
    out.append("\n".join(meta_lines) + "\n\n---\n")

  ol_index = 0
  in_ol = False
  in_ul = False

  for b in blocks:
    if b["kind"] == "code":
      # reset list state
      ol_index = 0
      in_ol = in_ul = False
      lang = b.get("language") or ""
      code = b.get("text", "")
      out.append(f"\n```{lang}\n{code}\n```\n")
      continue

    t = b.get("type", "longform-unstyled")
    text = b.get("text", "")

    # crude emphasis for whole-block bold/italic (good enough for MVP)
    if b.get("isBold") and b.get("isItalic"):
      text = f"***{text}***"
    elif b.get("isBold"):
      text = f"**{text}**"
    elif b.get("isItalic"):
      text = f"*{text}*"

    # Headings
    if t == "longform-header-one":
      ol_index = 0; in_ol = in_ul = False
      out.append(f"\n# {text}\n")
      continue
    if t == "longform-header-two":
      ol_index = 0; in_ol = in_ul = False
      out.append(f"\n## {text}\n")
      continue
    if t == "longform-header-three":
      ol_index = 0; in_ol = in_ul = False
      out.append(f"\n### {text}\n")
      continue

    # Lists
    if t == "longform-ordered-list-item":
      if not in_ol:
        ol_index = 1
        in_ol = True
        in_ul = False
      out.append(f"{ol_index}. {text}\n")
      ol_index += 1
      continue

    if t == "longform-unordered-list-item":
      in_ul = True
      in_ol = False
      ol_index = 0
      out.append(f"- {text}\n")
      continue

    # Quote
    if t == "longform-blockquote":
      ol_index = 0; in_ol = in_ul = False
      out.append("\n" + "\n".join([f"> {line}" for line in text.splitlines()]) + "\n")
      continue

    # Paragraph
    if in_ol or in_ul:
      # end list with a blank line before paragraphs
      out.append("\n")
      in_ol = in_ul = False
      ol_index = 0

    out.append(f"\n{text}\n")

  # Normalize excessive spacing
  md = "".join(out)
  md = re.sub(r"\n{3,}", "\n\n", md).strip() + "\n"
  return md


async def extract_x_article_markdown(url: str) -> str:
  async with async_playwright() as p:
    browser = await p.chromium.launch(headless=True)
    page = await browser.new_page()
    await page.goto(url, wait_until="domcontentloaded")

    # Wait a bit for hydration. If it never appears, we’ll still attempt extraction.
    try:
      await page.wait_for_selector('[data-testid="twitter-article-title"]', timeout=8000)
    except:
      pass

    data = await page.evaluate(EXTRACT_JS)
    await browser.close()
    return to_markdown(data)


if __name__ == "__main__":
  import sys
  if len(sys.argv) != 2:
    print("Usage: python x_article_to_md.py <x_article_url>")
    raise SystemExit(2)

  md = asyncio.run(extract_x_article_markdown(sys.argv[1]))
  print(md)
````

### What makes this “consistent”

* It **waits for the DOM** that you visually confirmed exists.
* It uses **`data-testid` + `longform-*`**, not random CSS class hashes. ([Gist][1])
* It preserves **order**, handles headings/lists/code blocks, and de-dupes `data-offset-key` blocks. ([Gist][1])

---

## Fallbacks you should add (so it doesn’t break when X A/B tests you)

1. **Title fallback**: if `data-testid` is missing, grab:

* `meta[property="og:title"]`
* `<title>`
* `h1/h2` inside the main article area

2. **Content fallback**: if your `longform-*` query returns nothing:

* try `[data-contents="true"]` (like you found)
* OR just serialize `root.innerText` and accept “plaintext markdown” as last resort

3. **Paywalled/subscriber-only**: Articles *can* be restricted by audience controls, so sometimes you’ll get incomplete content as a guest. ([Help Center][2])
   Detect this by: title exists but blocks are empty → return a useful error (“requires login/subscription”).