// Publishes all draft articles that belong to the thesis dataset
for (Knowledge__kav k : [SELECT KnowledgeArticleId FROM Knowledge__kav
                         WHERE PublishStatus = 'Draft' AND ThesisExternalID__c != null]) {
    KbManagement.PublishingService.publishArticle(k.KnowledgeArticleId, true);
}
