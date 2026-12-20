// Step 2 of replacing the articles: delete the archived thesis articles
for (Knowledge__kav k : [SELECT KnowledgeArticleId FROM Knowledge__kav
                         WHERE PublishStatus = 'Archived' AND ThesisExternalID__c != null]) {
    KbManagement.PublishingService.deleteArchivedArticle(k.KnowledgeArticleId);
}
