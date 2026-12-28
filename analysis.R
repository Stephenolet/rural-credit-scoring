d <- read.csv("data/credit.csv")
d$repayment_target <- as.integer(d$repaid_units/d$loan_units >= .9)
set.seed(42)
train <- sample(seq_len(nrow(d)), floor(.75*nrow(d)))
fit <- glm(repayment_target ~ area_ha + loan_units + zone, data=d[train,],family=binomial())
test <- d[-train,]
p <- predict(fit,newdata=test,type="response")
y <- test$repayment_target
n1 <- sum(y==1); n0 <- sum(y==0)
auc <- if(n1*n0>0) (sum(rank(p)[y==1])-n1*(n1+1)/2)/(n1*n0) else NA_real_
dir.create("outputs",showWarnings=FALSE)
write.csv(as.data.frame.matrix(table(actual=y,predicted=as.integer(p>=.5))),"outputs/confusion.csv")
write.csv(data.frame(auc=auc,brier=mean((p-y)^2)),"outputs/metrics.csv",row.names=FALSE)
write.csv(coef(summary(fit)),"outputs/coefficients.csv")
# ROC points from held-out data, including endpoints.
roc <- do.call(rbind,lapply(c(Inf,sort(unique(p),decreasing=TRUE)),function(t) {
  data.frame(threshold=t,tpr=if(n1) sum(p>=t & y==1)/n1 else NA_real_,
             fpr=if(n0) sum(p>=t & y==0)/n0 else NA_real_)
}))
write.csv(roc,"outputs/roc.csv",row.names=FALSE)
cat("Held-out AUC:",auc,"\n")
