import {
  Accordion,
  AccordionContent,
  AccordionItem,
  AccordionTrigger,
} from '@docs-reviewer/core';
import { CourseContent } from '../shared/types';
import ContentItem from './content-item';

interface ContentSectionsProps {
  contents: CourseContent[];
  onMarkComplete?: (contentId: string) => void;
}

const ContentSections = ({ contents, onMarkComplete }: ContentSectionsProps) => {
  const unseenContents = contents.filter(c => !c.completed);
  const seenContents = contents.filter(c => c.completed);

  return (
    <Accordion type="multiple" defaultValue={['unseen']} className="w-full">
      <AccordionItem value="unseen">
        <AccordionTrigger>
          <div className="flex items-center gap-2">
            <span>Content to Read/See</span>
            <span className="text-sm text-gray-500">({unseenContents.length})</span>
          </div>
        </AccordionTrigger>
        <AccordionContent>
          <div className="space-y-2">
            {unseenContents.length > 0 ? (
              unseenContents.map((content) => (
                <ContentItem
                  key={content.id}
                  content={content}
                  showMarkButton={true}
                  onMarkComplete={onMarkComplete}
                />
              ))
            ) : (
              <p className="text-sm text-gray-500">No unseen content</p>
            )}
          </div>
        </AccordionContent>
      </AccordionItem>
      <AccordionItem value="seen">
        <AccordionTrigger>
          <div className="flex items-center gap-2">
            <span>Completed Content</span>
            <span className="text-sm text-gray-500">({seenContents.length})</span>
          </div>
        </AccordionTrigger>
        <AccordionContent>
          <div className="space-y-2">
            {seenContents.map((content) => (
              <ContentItem key={content.id} content={content} />
            ))}
          </div>
        </AccordionContent>
      </AccordionItem>
    </Accordion>
  );
};

export default ContentSections;
