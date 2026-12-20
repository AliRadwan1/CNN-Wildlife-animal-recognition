# -*- coding: utf-8 -*-
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table,
                                TableStyle, Image, KeepTogether)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# ---- EDIT HERE -------------------------------------------------------------
CONTRIBUTIONS = ("[Replace with the real split of work, e.g. Ali Radwan: ...; Mohamed Ehab: ...; "
                 "Ayman Ahmed: ...]")
OUT = "/mnt/user-data/outputs/Project_Team39_AliRadwan_MohamedEhab_AymanAhmed.pdf"
# ----------------------------------------------------------------------------
FD = "/usr/share/fonts/truetype/liberation/"
for n, f in [("T", "LiberationSerif-Regular"), ("T-B", "LiberationSerif-Bold"),
             ("T-I", "LiberationSerif-Italic"), ("T-BI", "LiberationSerif-BoldItalic"),
             ("S", "LiberationSans-Regular"), ("S-B", "LiberationSans-Bold")]:
    pdfmetrics.registerFont(TTFont(n, FD + f + ".ttf"))
pdfmetrics.registerFontFamily("T", normal="T", bold="T-B", italic="T-I", boldItalic="T-BI")

W, H = A4
LM = RM = 0.8 * inch
body = ParagraphStyle("body", fontName="T", fontSize=11, leading=13.1, alignment=TA_JUSTIFY, spaceAfter=4)
h1 = ParagraphStyle("h1", fontName="T-B", fontSize=12.5, leading=15, spaceBefore=7, spaceAfter=3)
h2 = ParagraphStyle("h2", fontName="T-BI", fontSize=11, leading=13, spaceBefore=4, spaceAfter=2)
title = ParagraphStyle("title", fontName="T-B", fontSize=17, leading=20, alignment=TA_CENTER, spaceAfter=4)
auth = ParagraphStyle("auth", fontName="T", fontSize=11, leading=13, alignment=TA_CENTER)
affil = ParagraphStyle("affil", fontName="T-I", fontSize=10, leading=12, alignment=TA_CENTER, spaceAfter=6)
abst = ParagraphStyle("abst", parent=body, fontSize=10.5, leading=12.4, leftIndent=18, rightIndent=18)
cap = ParagraphStyle("cap", fontName="T", fontSize=9.2, leading=10.8, alignment=TA_JUSTIFY, spaceBefore=2, spaceAfter=7)
ref = ParagraphStyle("ref", fontName="T", fontSize=9.4, leading=11, leftIndent=16, firstLineIndent=-16, spaceAfter=1.5, alignment=TA_LEFT)
tc = ParagraphStyle("tc", fontName="S", fontSize=7.3, leading=8.6, alignment=TA_CENTER)
tcb = ParagraphStyle("tcb", parent=tc, fontName="S-B")
tl = ParagraphStyle("tl", parent=tc, alignment=TA_LEFT)

def P(t, s=body): return Paragraph(t, s)
FW = W - LM - RM

def fig(path, width_in, caption_html):
    from PIL import Image as PI
    w, h = PI.open(path).size
    img = Image(path, width=width_in * inch, height=width_in * inch * h / w)
    t = Table([[img]], colWidths=[FW]); t.setStyle(TableStyle([("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    return KeepTogether([Spacer(1, 3), t, P(caption_html, cap)])

def tbl(data, widths, header_rows=1, bold_rows=(), left_cols=(0,), caption=None, extra=None):
    rows = []
    for i, r in enumerate(data):
        row = []
        for j, c in enumerate(r):
            st = tcb if (i < header_rows or i in bold_rows) else (tl if j in left_cols else tc)
            if (i < header_rows or i in bold_rows) and j in left_cols: st = ParagraphStyle("x", parent=tcb, alignment=TA_LEFT)
            row.append(Paragraph(str(c), st))
        rows.append(row)
    t = Table(rows, colWidths=[w * inch for w in widths], repeatRows=header_rows)
    st = [("LINEABOVE", (0, 0), (-1, 0), 0.9, colors.black), ("LINEBELOW", (0, header_rows - 1), (-1, header_rows - 1), 0.5, colors.black),
          ("LINEBELOW", (0, -1), (-1, -1), 0.9, colors.black), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
          ("TOPPADDING", (0, 0), (-1, -1), 1.8), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.8),
          ("LEFTPADDING", (0, 0), (-1, -1), 2.5), ("RIGHTPADDING", (0, 0), (-1, -1), 2.5)]
    if extra: st += extra
    t.setStyle(TableStyle(st))
    return t

story = []
story += [P("Transfer Learning, Fine-Tuning and Grad-CAM for 90-Class Wildlife Image Recognition with Pretrained CNNs", title),
          P("Ali Radwan &nbsp;&nbsp;·&nbsp;&nbsp; Mohamed Ehab &nbsp;&nbsp;·&nbsp;&nbsp; Ayman Ahmed", auth),
          P("Team 39 · Selected Topics in AI · Faculty of Computers and Artificial Intelligence, Cairo University · December 2026 · "
            "Dataset 9: <font name='S' size='8.5'>mertcobanov/animals</font>", affil)]

story += [P("<b>Abstract.</b> Automatic recognition of animal species supports biodiversity monitoring and camera-trap analysis, but "
            "labelled images per species are usually scarce. We study transfer learning with ImageNet-pretrained CNNs on the 90-class "
            "<i>animals</i> dataset (5,400 images; 3,780 / 810 / 810 for training / validation / test). With a frozen backbone and a new linear head, "
            "ResNet-50, DenseNet-121 and GoogLeNet reach 92.84%, 92.35% and 90.49% test accuracy. ResNet-50, chosen by validation macro-F1 (0.9352), "
            "is then fine-tuned progressively (last stage, then the whole network). Fine-tuning raised validation macro-F1 marginally (0.9352 to 0.9380) "
            "but not test performance (accuracy 92.84% to 92.47%, macro-F1 0.9275 to 0.9242), while cumulative training time grew from 370 s to 954 s. "
            "Grad-CAM shows more concentrated and more confident attention after fine-tuning, but also more confident errors on look-alike species "
            "(dolphin/whale, mouse/rat). For natural animal photographs and about 42 images per class, a frozen ImageNet backbone is already close to the "
            "attainable accuracy.", abst), Spacer(1, 2)]

# ---------------- 1 Introduction ----------------
story += [P("1&nbsp;&nbsp;Introduction", h1),
 P("Knowing which animals appear in a photograph is a practical problem. Conservation biologists and park managers collect millions of "
   "camera-trap images that cannot be labelled by hand [1, 2]; citizen-science platforms, educators and farmers also need quick species "
   "identification. The task is hard for several reasons: the same species varies strongly in pose, age, scale, lighting and habitat (forest, "
   "underwater, macro shots); different species can look alike (dolphin and whale, mouse and rat, deer and reindeer); and images collected from the "
   "web contain hands, drawings, text banners and watermarks that are unrelated to the animal."),
 P("Training a deep CNN from scratch needs far more data than a typical species collection offers. <i>Transfer learning</i> reuses a network "
   "pretrained on ImageNet [3], whose early layers capture generic edges and textures and whose later layers capture object parts that transfer "
   "well to other natural-image tasks [4]. There are two common regimes: <i>feature extraction</i>, where the backbone is frozen and only a new "
   "classification head is trained, and <i>fine-tuning</i>, where some or all backbone layers are also updated. Fine-tuning can adapt the features "
   "to the new domain, but it costs more time and, with few images, can overfit."),
 P("<b>Contributions.</b> (i) A controlled comparison of three pretrained CNNs under an identical protocol on a balanced 90-class animal dataset; "
   "(ii) progressive fine-tuning of the best model, measured with six metric groups before and after; (iii) a from-scratch Grad-CAM "
   "implementation used, qualitatively and with simple focus statistics, to compare the frozen and the fine-tuned model; and (iv) an evidence-based "
   "discussion of why, on this dataset, fine-tuning brought no measurable benefit.")]

# ---------------- 2 Dataset ----------------
story += [P("2&nbsp;&nbsp;Dataset and preprocessing", h1),
 P("<b>Source and size.</b> We use <font name='S' size='9.5'>mertcobanov/animals</font> from the Hugging Face Hub [5], loaded with "
   "<font name='S' size='9.5'>datasets.load_dataset</font>. It has a single labelled split of 5,400 images in 90 classes (mammals, birds, insects, marine "
   "animals, reptiles; Fig. 1), with exactly 60 images per class, so the dataset is perfectly balanced (imbalance ratio 1.00). All images are valid "
   "RGB files (0 corrupt). Image sizes vary widely: width 145 to 4,928 px (median 480), height 120 to 4,064 px (median 348), aspect ratio "
   "0.42 to 3.50 (median 1.50). The class-balanced sampling rule (at most 8,000 images, seed 42) leaves all 5,400 images, because only 60 per class exist."),
 P("<b>Split.</b> A stratified 70 / 15 / 15 split with seed 42 gives 3,780 training, 810 validation and 810 test images, i.e. 42 / 9 / 9 per class. "
   "The split indices are stored and disjointness is asserted in the notebook. The test set is used only for final reporting; model selection "
   "and early stopping use the validation set."),
 fig("/home/claude/paper/figs/f1_dist.png", 7.0, "<b>Fig. 1.</b> Class distribution across the training, validation and test splits for all 90 classes (42 / 9 / 9 images per class)."),
 fig("/home/claude/paper/figs/f2_samples.png", 7.0, "<b>Fig. 2.</b> Twelve sample training images with class name and original size. Note the varied viewpoints and backgrounds, "
     "a stock-photo watermark (pelecaniformes), and a close-up of a hand-held animal."),
 P("<b>Preprocessing.</b> Every image is converted to 3-channel RGB. Validation and test images use Resize(256) followed by CenterCrop(224), which keeps "
   "the aspect ratio, and are cached once. Training images are cached with their longest side capped at 512 px (to save memory and decoding time) "
   "and then augmented on the fly. All tensors are normalised with the ImageNet mean (0.485, 0.456, 0.406) and standard deviation (0.229, 0.224, 0.225), "
   "which is what the pretrained weights expect."),
 P("<b>Augmentation (training only).</b> RandomResizedCrop(224, scale 0.75 to 1.0, ratio 0.8 to 1.25) simulates different framing while keeping most "
   "of the animal visible; horizontal flip (p = 0.5) is safe because a species does not depend on facing direction; rotation of up to 15 degrees "
   "mimics camera tilt; we use <i>no vertical flip</i> since animals are normally upright and orientation gives context. Colour jitter "
   "(brightness, contrast and saturation 0.2) simulates shade and sunlight, but hue is limited to 0.05 because colour and markings help "
   "separate similar species (tiger/leopard/lion, bee/fly, moth/butterfly).")]

# ---------------- 3 Methodology ----------------
story += [P("3&nbsp;&nbsp;Methodology", h1),
 P("3.1&nbsp;&nbsp;Architectures", h2),
 P("All three networks come from <font name='S' size='9.5'>torchvision.models</font> with ImageNet weights and a new 90-way linear layer. "
   "<b>ResNet-50</b> [6] stacks bottleneck blocks with identity shortcuts in four stages (layer1 to layer4); its new <i>fc</i> maps 2,048 features to "
   "90 classes (23.7 M parameters in total, weights IMAGENET1K_V2). <b>DenseNet-121</b> [7] connects each layer to all earlier layers of its dense block "
   "by concatenation, which encourages feature reuse (7.05 M parameters, head 1,024 to 90, weights IMAGENET1K_V1). <b>GoogLeNet</b> [8] is built from "
   "Inception modules that apply 1x1, 3x3 and 5x5 convolutions and pooling in parallel (5.69 M parameters, head 1,024 to 90, auxiliary heads disabled, "
   "weights IMAGENET1K_V1)."),
 P("3.2&nbsp;&nbsp;Transfer learning (feature extraction)", h2),
 P("For each model the whole backbone is frozen and only the new head is trained for 10 epochs with AdamW [9] (learning rate 1e-3, weight decay 1e-2), "
   "batch size 32 and cross-entropy loss. BatchNorm layers of frozen blocks stay in <i>eval()</i> mode so that the ImageNet running statistics do not drift. "
   "The seed (42), data and training loader are reset before each model, and the checkpoint of the epoch with the highest validation macro-F1 is kept."),
 P("3.3&nbsp;&nbsp;Fine-tuning strategy", h2),
 P("The model with the highest validation macro-F1 is fine-tuned starting from its feature-extraction checkpoint. <i>Level 1</i> unfreezes the last "
   "stage (layer4) and the head, with learning rates 1e-4 (backbone) and 1e-3 (head), for at most 12 epochs. <i>Level 2</i> starts from the best Level 1 "
   "checkpoint, unfreezes the whole network, and uses lower rates, 5e-5 (backbone) and 5e-4 (head), for at most 15 epochs. Both levels use weight decay 1e-4, "
   "frozen BatchNorm layers in eval mode, and early stopping on validation macro-F1 (patience 4). The level with the higher validation macro-F1 is the final model."),
 P("3.4&nbsp;&nbsp;Evaluation measures", h2),
 P("All measures are computed on the 810 test images: accuracy; macro and weighted precision, recall and F1 (scikit-learn); <i>training time</i> as the "
   "wall-clock seconds of the whole training loop (including the per-epoch validation pass) and seconds per epoch; <i>inference time</i> as the mean "
   "milliseconds per image at batch size 1 over the test set after 10 warm-up passes, with <i>torch.cuda.synchronize()</i> before and after each "
   "forward pass (data loading excluded), plus throughput in images/s at batch size 64. Everything ran on one NVIDIA GeForce RTX 4060 Laptop GPU with "
   "PyTorch 2.9.1 [11] and torchvision 0.24.1."),
 P("3.5&nbsp;&nbsp;Grad-CAM", h2),
 P("We implemented Grad-CAM [10] with forward and backward hooks on the last convolutional block of ResNet-50 (<i>layer4[-1]</i>, 7x7x2048 maps). For the predicted class <i>c</i> the channel weights are the spatially averaged gradients of the class score, and the map is a ReLU of the weighted sum of the feature maps (upsampled bilinearly to 224x224, min-max normalised and overlaid on the image):"),
 Paragraph("&alpha;<sub>k</sub> = (1/Z) &Sigma;<sub>i,j</sub> &part;y<super>c</super>/&part;A<super>k</super>(i,j), &nbsp;&nbsp;&nbsp; L = ReLU(&Sigma;<sub>k</sub> &alpha;<sub>k</sub> A<super>k</super>).", ParagraphStyle('eq', parent=body, alignment=TA_CENTER, leading=17, spaceAfter=2)),
 P("Using the model's own predicted class means the map explains why the model decided as it did. To quantify focus on 180 test images (2 per class) we report the fraction of pixels with map value &ge; 0.5 and &ge; 0.7 and the normalised spatial entropy of the "
   "map (lower means more concentrated).")]

# ---------------- 4 Results ----------------
story += [P("4&nbsp;&nbsp;Results and discussion", h1), P("4.1&nbsp;&nbsp;Feature extraction and choice of the best model", h2)]
t1 = [["Model", "Val<br/>F1", "Test<br/>acc.", "Macro<br/>P", "Macro<br/>R", "Macro<br/>F1", "Train<br/>time (s)", "s /<br/>epoch", "Latency<br/>(ms/img)", "Thr.<br/>(img/s)", "Trainable<br/>params", "Total<br/>params"],
      ["ResNet-50", "0.9352", "0.9284", "0.9345", "0.9284", "0.9275", "370.3", "37.0", "6.97", "530.3", "184,410", "23.69 M"],
      ["DenseNet-121", "0.9189", "0.9235", "0.9362", "0.9235", "0.9234", "365.1", "36.5", "17.19", "491.5", "92,250", "7.05 M"],
      ["GoogLeNet", "0.8822", "0.9049", "0.9134", "0.9049", "0.9030", "342.3", "34.2", "7.81", "1404.2", "92,250", "5.69 M"]]
story += [P("Table 1 compares the three frozen-backbone models. ResNet-50 has the highest validation macro-F1 (0.9352 versus 0.9189 and 0.8822) and is also best on the "
            "test set (accuracy 92.84%), so it is the model we fine-tune. In terms of cost, the three models train in about the same time (342 to 370 s) because the "
            "frozen forward pass dominates. ResNet-50 is the largest network (23.7 M parameters) but has the lowest batch-1 latency (6.97 ms); DenseNet-121 is the slowest (17.19 ms), "
            "probably because of its many small layers and concatenations, and GoogLeNet has the highest throughput (1,404 img/s) but the lowest accuracy. "
            "ResNet-50 therefore offers the best accuracy and latency at the price of model size. Two caveats: the test-accuracy gap between ResNet-50 and DenseNet-121 is only "
            "four images out of 810, and ResNet-50 uses the newer V2 ImageNet weights whereas the other two use V1, so the ranking is partly a weights effect. "
            "Weighted P/R/F1 equal the macro values to four decimals because the test set is balanced, and are omitted from the table.")]
story += [KeepTogether([tbl(t1, [0.95, 0.5, 0.5, 0.5, 0.5, 0.5, 0.58, 0.45, 0.62, 0.55, 0.65, 0.55], extra=[("BACKGROUND", (0, 1), (-1, 1), colors.Color(.93, .96, .99))]),
                        P("<b>Table 1.</b> Frozen-backbone models. &ldquo;Val F1&rdquo; is the validation macro-F1 used for model selection; all other quality columns are macro averages or accuracy on the test set; Thr. = throughput at batch size 64.", cap)])]
story += [P("4.2&nbsp;&nbsp;Fine-tuning ResNet-50", h2),
 P("Table 2 and Fig. 3 show the two fine-tuning levels. Level 1 reached a validation macro-F1 of 0.9369 (best epoch 4, early stop after 8 epochs) and Level 2 "
   "0.9380 (best epoch 2, stop after 6), so Level 2 is the final model; the difference of 0.0011 is about one validation image and the choice is effectively a tie. "
   "Training accuracy is close to 100% while validation accuracy stays near 93% and validation loss stops improving (Fig. 3), a sign that the extra capacity is used to "
   "fit the training set rather than to generalise."),
 KeepTogether([tbl([["Stage", "Val macro-F1", "Val acc.", "Val loss", "Epochs run / best", "Stage time (s)", "Trainable params"],
        ["Feature extraction (frozen)", "0.9352", "0.9358", "0.3593", "10 / 10", "370.3", "184,410"],
        ["Fine-tune Level 1 (layer4 + head)", "0.9369", "0.9370", "0.2290", "8 / 4", "289.0", "15,149,146"],
        ["Fine-tune Level 2 (full network)", "0.9380", "0.9383", "0.2810", "6 / 2", "295.1", "23,692,442"]],
        [2.15, 0.8, 0.6, 0.6, 0.95, 0.85, 0.95], bold_rows=(3,)),
        P("<b>Table 2.</b> ResNet-50, validation results of the feature-extraction model and of the two fine-tuning levels (selection of the final model).", cap)]),
 fig("/home/claude/paper/figs/f3_curves.png", 7.0, "<b>Fig. 3.</b> ResNet-50 training and validation loss, accuracy and validation macro-F1 over the 24 cumulative epochs (dashed line: start of Level 1, dotted line: start of "
     "Level 2; star: final model, epoch 20). Level 2 resumes from the best Level 1 checkpoint."),
 P("Table 3 compares the final model with the frozen one on the test set. Accuracy, precision, recall and F1 all moved by less than 0.4 percentage points, and downwards: accuracy "
   "92.84% to 92.47% and macro-F1 0.9275 to 0.9242. Fine-tuning fixed 16 test images that the frozen model got wrong and broke 19 that it got right (net &minus;3); "
   "an exact sign test on these 35 changed predictions gives p &asymp; 0.74, and the binomial standard error of an accuracy of about 0.92 on 810 images is about 0.9 points. "
   "The two models are therefore statistically indistinguishable on this test set. Training time rose by 58% for the fine-tuning phase (584 s) and by 158% cumulatively (954 s versus 370 s), "
   "and the number of trainable parameters grew 128-fold. Inference cost is unchanged because the architecture is the same; the 4.5% lower latency "
   "is measurement noise, not a real speed-up (throughput: 530.3 versus 530.2 img/s)."),
 KeepTogether([tbl([["Measure", "Before (frozen)", "After (fine-tuned)", "Change"],
        ["Test accuracy", "0.9284", "0.9247", "&minus;0.0037"],
        ["Macro precision / weighted precision", "0.9345", "0.9329", "&minus;0.0016"],
        ["Macro recall / weighted recall", "0.9284", "0.9247", "&minus;0.0037"],
        ["Macro F1 / weighted F1", "0.9275", "0.9242", "&minus;0.0033"],
        ["Training time, this stage (s)", "370.3", "584.1", "+213.9 (+57.8%)"],
        ["Training time, cumulative FE + FT (s)", "370.3", "954.4", "+584.1 (+157.8%)"],
        ["Seconds per epoch", "37.0", "41.7", "+4.7 (+12.7%)"],
        ["Inference latency, batch 1 (ms/img)", "6.965", "6.651", "&minus;0.314 (&minus;4.5%)"],
        ["Throughput, batch 64 (img/s)", "530.3", "530.2", "&minus;0.1 (&minus;0.01%)"],
        ["Trainable / total parameters", "184,410 / 23.69 M", "23.69 M / 23.69 M", "+23,508,032 trainable"]],
        [2.65, 1.3, 1.4, 1.6]),
        P("<b>Table 3.</b> ResNet-50 on the test set before (feature extraction) and after (Level 2 fine-tuning), with the change of every measure.", cap)]),
 fig("/home/claude/paper/figs/f4_conf.png", 7.0, "<b>Fig. 4.</b> Final model on the test set. (a) Row-normalised confusion matrix in alphabetical class order (a labelled full-size version is in the notebook); "
     "the diagonal dominates. (b) The 15 most frequent errors: they involve visually or taxonomically close animals."),
 P("The remaining errors (Fig. 4) concentrate on look-alike pairs: dolphin to whale, shark to whale and mouse to rat (3 of 9 test images each), then boar to pig, octopus to squid and reindeer to deer. "
   "At class level, the largest F1 gains from fine-tuning were owl (+0.158), moth (+0.133) and hamster (+0.099), and the largest losses ox (&minus;0.143), cow (&minus;0.122) and donkey (&minus;0.111); "
   "with only nine test images per class, such per-class changes are individually noisy.")]

story += [P("4.3&nbsp;&nbsp;Grad-CAM analysis", h2),
 fig("/home/claude/paper/figs/f5_gradcam.png", 7.0, "<b>Fig. 5.</b> Grad-CAM of the frozen (FE) and fine-tuned (FT) ResNet-50 on four test images classified correctly and four misclassified by the final model. "
     "Under each map: the class each model predicted, its confidence, and whether it is correct (green) or not (red)."),
 P("Fig. 5 shows the maps. For correct predictions, the fine-tuned model concentrates on diagnostic regions: the pig's snout and lower face (the frozen model called this image a boar, 59.9%), "
   "the turtle's patterned shell with less water around it, and the body of the adult sheep instead of all three animals. For the owl, the fine-tuned map is flat (see below), although the prediction became correct. "
   "Over 180 test images (Table 4), the area with map value &ge; 0.5 shrank from 10.7% to 7.5% of the image, and the normalised entropy fell from 0.914 to 0.887, i.e. the attention became smaller and sharper. "
   "Mean confidence on the true class rose from 0.795 to 0.915."),
 KeepTogether([tbl([["Statistic (180 test images)", "Frozen (FE)", "Fine-tuned (FT)", "Change"],
        ["Mean area with CAM &ge; 0.5 (lower = sharper)", "0.1071", "0.0748", "&minus;0.0323"],
        ["Mean area with CAM &ge; 0.7 (lower = sharper)", "0.0429", "0.0301", "&minus;0.0128"],
        ["Mean normalised spatial entropy (lower = focused)", "0.9144", "0.8865", "&minus;0.0280"],
        ["Mean confidence on the true class", "0.7952", "0.9149", "+0.1197"],
        ["Mean confidence, correct predictions", "0.8213", "0.9646", "+0.1434"],
        ["Mean confidence, misclassifications", "0.5458", "0.7095", "+0.1638"]],
        [3.1, 1.1, 1.2, 0.9]),
        P("<b>Table 4.</b> Quantitative Grad-CAM focus statistics for the frozen and the fine-tuned ResNet-50.", cap)]),
 P("Tighter focus did not prevent mistakes. On the misclassified examples the fine-tuned model is far more confident in its wrong answer: dolphin to whale 68.2% to 100%, horse to donkey 52.5% to 99.8%, "
   "wombat to porcupine 48.4% to 99.1% and moth to bee 98.5% (the frozen model said caterpillar, 40.6%); overall, mean confidence on misclassified images rose from 0.546 to 0.710. "
   "For the wombat, the fine-tuned map moves away from the face to a corner of the picture that contains the word &ldquo;WOMBAT&rdquo; printed on the artwork, i.e. a non-animal cue. "
   "Two fine-tuned maps (owl and horse) are completely flat: after the ReLU no positive evidence remained, so the map is empty. These empty maps count as zero area and maximal entropy in Table 4, "
   "so part of the apparent sharpening is an artefact of the statistic; we did not investigate this further.")]

story += [P("4.4&nbsp;&nbsp;Why did fine-tuning change the results?", h2),
 P("<b>(1) What ImageNet already provides, and the domain gap.</b> ImageNet contains many animal classes, so frozen features already encode fur, feathers, eyes, limbs and shapes; "
   "a linear head on top reaches 92.8% accuracy and a validation macro-F1 of 0.935 after only a few epochs (Fig. 3). The gap to this dataset is smaller than for, say, medical images but not zero: "
   "classes are defined at different taxonomic levels (&ldquo;cat&rdquo; and &ldquo;dog&rdquo; cover many ImageNet breeds, &ldquo;pelecaniformes&rdquo; is an order), images are web-scraped with watermarks, "
   "text, drawings and human hands, and some views are unusual (aerial dolphin, macro moth). Fine-tuning can reshape the upper filters toward these cases, which fits the gains for owl and moth, "
   "but the remaining errors are mostly between near-identical species, which more adaptation does not obviously resolve with 42 examples per class."),
 P("<b>(2) Grad-CAM.</b> After fine-tuning, maps are on average smaller (10.7% to 7.5% active area) and more concentrated, and confidence rises, "
   "but this sharper focus is sometimes on the wrong cue (text banner) or absent (empty maps), and confidence on wrong answers rises as much as on right ones. "
   "Fine-tuning thus made the model more decisive, not more correct."),
 P("<b>(3) Costs.</b> Cumulative training took 954 s instead of 370 s (2.6 times), with 128 times more trainable parameters. The gap between training and validation accuracy at the selected checkpoint "
   "grew from 4.9 points (98.4% versus 93.6%) to 6.0 points (99.9% versus 93.8%): the larger model memorises the 3,780 training images more completely, even with lower backbone rates, weight decay and early stopping. "
   "Inference time and throughput are unchanged."),
 P("<b>(4) Did it help?</b> No, not measurably. Validation macro-F1 rose by 0.0028 (about two images), test macro-F1 fell by 0.0033 (net three images), and both changes are within sampling noise. "
   "The likely reasons are that ImageNet features are already well matched to natural animal photographs and that 42 images per class give little new signal for 23.7 M free parameters; "
   "early stopping on the same 810 validation images also selects the checkpoint rather noisily (best epochs 4 and 2). For this dataset, feature extraction gives practically the same accuracy at 39% of the training time."),
 P("<b>Limitations.</b> One seed and one split; a small test set (9 images per class); ResNet-50 uses V2 and the other models V1 weights; no hyper-parameter search; timings come from a single laptop GPU "
   "(not a Colab GPU) and depend on the hardware; Grad-CAM is computed for the predicted class on a coarse 7x7 grid, and its statistics are affected by empty maps; label quality (watermarks, drawings) was not audited.")]

# ---------------- 5 Conclusion ----------------
story += [P("5&nbsp;&nbsp;Conclusion", h1),
 P("On a balanced 90-class animal dataset, a frozen ImageNet ResNet-50 with a new linear head reached 92.84% test accuracy and was the best of three backbones by validation macro-F1. "
   "Progressive fine-tuning raised training accuracy to about 99.9% but not test accuracy (92.47%), made Grad-CAM attention smaller and the model more confident, and increased training time by a factor of 2.6. "
   "With about 42 images per class, feature extraction is therefore the more economical choice here. As future work we propose repeating the comparison over several seeds and "
   "cross-validation folds with a paired significance test, combined with a regularised fine-tuning recipe (layer-wise learning-rate decay and label smoothing) to see whether any gain exceeds the noise.")]

story += [P("<b>Author contributions.</b> " + CONTRIBUTIONS, body),
          P("References", h1)]
refs = [
 "M. S. Norouzzadeh et al., &ldquo;Automatically identifying, counting, and describing wild animals in camera-trap images with deep learning,&rdquo; <i>Proc. Natl. Acad. Sci. USA</i>, vol. 115, no. 25, pp. E5716&ndash;E5725, 2018.",
 "D. Tuia et al., &ldquo;Perspectives in machine learning for wildlife conservation,&rdquo; <i>Nature Communications</i>, vol. 13, art. 792, 2022.",
 "J. Deng, W. Dong, R. Socher, L.-J. Li, K. Li and L. Fei-Fei, &ldquo;ImageNet: A large-scale hierarchical image database,&rdquo; in <i>Proc. IEEE CVPR</i>, 2009, pp. 248&ndash;255.",
 "J. Yosinski, J. Clune, Y. Bengio and H. Lipson, &ldquo;How transferable are features in deep neural networks?&rdquo; in <i>Advances in Neural Information Processing Systems 27</i>, 2014.",
 "mertcobanov, &ldquo;animals&rdquo; (90-class animal image dataset), Hugging Face Datasets, https://huggingface.co/datasets/mertcobanov/animals (accessed December 2026).",
 "K. He, X. Zhang, S. Ren and J. Sun, &ldquo;Deep residual learning for image recognition,&rdquo; in <i>Proc. IEEE CVPR</i>, 2016, pp. 770&ndash;778.",
 "G. Huang, Z. Liu, L. van der Maaten and K. Q. Weinberger, &ldquo;Densely connected convolutional networks,&rdquo; in <i>Proc. IEEE CVPR</i>, 2017, pp. 4700&ndash;4708.",
 "C. Szegedy et al., &ldquo;Going deeper with convolutions,&rdquo; in <i>Proc. IEEE CVPR</i>, 2015, pp. 1&ndash;9.",
 "I. Loshchilov and F. Hutter, &ldquo;Decoupled weight decay regularization,&rdquo; in <i>Proc. ICLR</i>, 2019.",
 "R. R. Selvaraju, M. Cogswell, A. Das, R. Vedantam, D. Parikh and D. Batra, &ldquo;Grad-CAM: Visual explanations from deep networks via gradient-based localization,&rdquo; in <i>Proc. IEEE ICCV</i>, 2017, pp. 618&ndash;626.",
 "A. Paszke et al., &ldquo;PyTorch: An imperative style, high-performance deep learning library,&rdquo; in <i>Advances in Neural Information Processing Systems 32</i>, 2019.",
]
for i, r in enumerate(refs, 1):
    story.append(P(f"[{i}]&nbsp;&nbsp;{r}", ref))

def footer(c, d):
    c.saveState(); c.setFont("T", 9)
    c.drawCentredString(W / 2, 0.45 * inch, f"{d.page}")
    c.setFont("T-I", 8.5); c.setFillColor(colors.grey)
    c.drawString(LM, H - 0.5 * inch, "Team 39 · Transfer Learning, Fine-Tuning and Grad-CAM on mertcobanov/animals")
    c.restoreState()

doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=LM, rightMargin=RM, topMargin=0.75 * inch, bottomMargin=0.7 * inch,
                      title="Transfer Learning, Fine-Tuning and Grad-CAM for 90-Class Wildlife Image Recognition",
                      author="Ali Radwan, Mohamed Ehab, Ayman Ahmed")
doc.addPageTemplates([PageTemplate(id="p", frames=[Frame(LM, 0.7 * inch, FW, H - 1.45 * inch, id="f", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)], onPage=footer)])
doc.build(story)
print("built")
